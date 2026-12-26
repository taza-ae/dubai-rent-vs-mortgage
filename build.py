"""Rebuild all published research tables and charts offline. Python 3.9+."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
from itertools import product
from math import expm1, log1p
from statistics import median

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true", help="Compare all outputs without writing")
args = parser.parse_args()
inputs = {}
for entry in json.loads((HERE / "sources.json").read_text(encoding="utf-8")):
    raw = (HERE / entry["file"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != entry["sha256"]:
        raise ValueError("Source checksum mismatch for " + entry["file"])
    inputs[Path(entry["file"]).stem] = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))


def jsonfile(name, value):
    save(name + ".json", json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))


def save(name, text):
    data = (text.rstrip() + "\n").encode("utf-8")
    if args.check:
        if (HERE / name).read_bytes() != data:
            raise ValueError(f"Difference in {name}")
        print("Verified", name)
    else:
        (HERE / name).write_bytes(data)


def table(name, rows):
    text = io.StringIO()
    writer = csv.DictWriter(text, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    save(name + ".csv", text.getvalue())


INK, MUTED, TEAL, ORANGE, RULE = "#10284c", "#49616c", "#077568", "#b64216", "#d5dfdf"
svg = []


def label(x, y, text, size=21, color=INK, weight=400, anchor="start"):
    svg.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" '
               f'font-weight="{weight}" fill="{color}">{escape(str(text))}</text>')


def line(x1, y1, x2, y2, color=RULE, width=1):
    svg.append(f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" '
               f'stroke="{color}" stroke-width="{width}" fill="none"/>')


def dot(x, y, color=TEAL, radius=7):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')


def begin(height, section, title, subtitle):
    svg.clear()
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 {height}" '
                f'width="1060" height="{height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc>',
                '<rect width="100%" height="100%" fill="#ffffff"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    label(38, 45, "TAZA     /     DUBAI     +     " + section.upper(), 18, TEAL, 700)
    label(38, 98, title, 37, INK, 700)
    label(38, 138, subtitle, 21, MUTED)


def finish(name, height, credit):
    line(38, height - 66, 1022, height - 66)
    label(38, height - 26, "Taza  ·  taza.ae      /      " + credit, 17, MUTED)
    svg.append("</g></svg>")
    text = "\n".join(svg)
    ET.fromstring(text)
    save(name + ".svg", text)


def primary(rows):
    table("data", rows)
    jsonfile("records", rows)


def bar(y, value, maximum, text, start=295, length=563, color=TEAL, h=24):
    assert 0 <= value <= maximum
    line(start, y, start+length, y, "#e6eff1", h)
    line(start, y, start+length*value/maximum, y, color, h)
    label(1018, y+7, text, 21, INK, 700, "end")


rules = {r["id"]: json.loads(r["value"]) for r in inputs["mortgage_rules"]}
bounds = {r["buyer"]: r["ltv_max"] for r in rules["cbuae.ltv"]
          if r["home"] == "second_or_investment"}
assert bounds == {"expatriate": 0.60, "uae_national": 0.65}
assert rules["cbuae.tenor_max"] == 25 and rules["cbuae.dbr_rent_deduction"] == 2


def debt(rate, ltv=60, years=25):
    """Annual scheduled principal and interest as a percentage of price."""
    if rate == 0:
        return ltv/years
    r = rate / 1200
    return 12*ltv*r / -expm1(-12*years*log1p(r))


def limit(cash, ltv=60, years=25):
    """Nominal annual rate in percent at which available cash equals debt service."""
    if cash < debt(0, ltv, years):
        return None
    lo, hi = 0.0, 100.0
    assert debt(hi, ltv, years) > cash
    for _ in range(55):
        mid = (lo+hi)/2
        if debt(mid, ltv, years) > cash:
            hi = mid
        else:
            lo = mid
    assert abs(debt(lo, ltv, years)-cash) < 1e-10
    return round(lo, 5)


for row in inputs["payment_sensitivity"]:
    check = debt(float(row["rate_pct"]), 100, int(row["term_years"])) * 10000/12
    assert abs(check-float(row["payment_aed"])) < 0.00501


def rent(row, lost=0, extra=0):
    return row["after_charge_pct"] - row["gross_pct"] * lost/12 - extra


rows = []
for source in inputs["areas"]:
    assert source["period"] == "2025-12-01/2026-11-30"
    row = dict(area=source["area"], buildings=int(source["buildings"]),
               contracts=int(source["rental_contracts"]), gross_pct=float(source["gross_yield_pct"]),
               after_charge_pct=float(source["net_yield_pct"]))
    assert 0 < row["after_charge_pct"] < row["gross_pct"]
    annual = debt(6)
    row.update(ten_month_cash_pct=round(rent(row, 2), 6),
               debt_pct=round(annual, 6),
               balance_full_aed_per_million=round((rent(row)-annual)*10000, 2),
               balance_ten_aed_per_million=round((rent(row, 2)-annual)*10000, 2),
               max_lost_months=round((rent(row)-annual)*12/row["gross_pct"], 5) if rent(row)>=annual else None,
               rate_full_pct=limit(rent(row)), rate_ten_pct=limit(rent(row, 2)),
               max_ltv_ten_pct=round(100*rent(row, 2)/debt(6,100), 5))
    rows.append(row)
rows.sort(key=lambda r: -r["rate_ten_pct"])
assert len(rows) == len({r["area"] for r in rows}) == 26
assert sum(r["balance_full_aed_per_million"]>=0 for r in rows) == 23
assert sum(r["balance_ten_aed_per_million"]>=0 for r in rows) == 17
primary(rows)

# A rate, a term, an LTV, a rental interruption and an additional cost allowance.
tests = []
for ltv, years, rate, lost, extra in product((50,60,65), (15,20,25), range(3,10), range(4), (0,0.5,1)):
    due = debt(rate, ltv, years)
    balances = [rent(r, lost, extra) - due for r in rows]
    # A published yield is rounded to 0.01 percentage point. Allow both inputs
    # to move against the scenario, and then both to move in its favour.
    margin = 0.005*(1+lost/12)
    tests.append(dict(ltv_pct=ltv, years=years, rate_pct=rate, months_lost=lost,
                      other_cost_pct_price=extra, debt_pct=round(due, 6),
                      areas_covered=sum(x>=0 for x in balances),
                      low_count=sum(x>=margin for x in balances),
                      high_count=sum(x>=-margin for x in balances),
                      median_balance_aed_per_million=round(median(balances)*10000,2)))
table("scenarios", tests)
limits = []
for r, ltv, years, lost in product(rows, (50,60,65), (15,20,25), (0,1,2,3)):
    cash = rent(r,lost)
    limits.append(dict(area=r["area"], ltv_pct=ltv, years=years, months_lost=lost,
                       cash_pct=round(cash,6), break_even_rate_pct=limit(cash, ltv, years)))
table("rates", limits)

coverage = []
for minimum, lost in product((5,10,15,20,30), (0,1,2)):
    group = [r for r in rows if r["buildings"]>=minimum]
    coverage.append(dict(min_buildings=minimum, months_lost=lost, areas=len(group),
                         covered_at_6pct=sum(rent(r,lost)>=debt(6) for r in group),
                         median_rate_pct=round(median(limit(rent(r,lost)) for r in group),5)))
table("samples", coverage)

height = 651
begin(height, "Investment mortgages", "How many areas cover the payments?",
      "Out of 26 Dubai apartment markets  /  60% financed over 25 years  /  After the service charge")
for x, color, title in ((38, TEAL, "12 months of rent"), (365, ORANGE, "10 months of rent")):
    line(x, 185, x+31, 185, color, 5)
    dot(x+16, 185, color, 6)
    label(x+46, 192, title, 21, color, 700)
for tick in (0,5,10,15,20,26):
    y = 503 - 10*tick
    line(102, y, 962, y)
    label(83, y+6, tick, 18, MUTED, anchor="end")
for rate in range(4,9):
    x = 171+186*(rate-4)
    label(x, 541, f"{rate}%", 20, INK, 700, "middle")
    for offset, color, lost in ((-28, TEAL, 0), (28, ORANGE, 2)):
        count = sum(rent(r,lost)>=debt(rate) for r in rows)
        y = 503-count*10
        line(x+offset, 503, x+offset, y, color, 41)
        label(x+offset, y-9, count, 20, color, 700, "middle")
label(1015, 541, "Rate", 19, MUTED, anchor="end")
finish("chart", height, "DLD records and CBUAE rules   •   Year to November 2026   •   Illustrative nominal rates")

height = 1315
begin(height, "Payment thresholds", "The rate at which the rent runs out",
      "Annual loan rate at cash break-even  /  60% financed over 25 years  /  After the service charge")
for x, color, title in ((39, ORANGE, "10 months of rent"), (355, TEAL, "12 months of rent")):
    dot(x+7, 182, color, 7)
    label(x+24, 189, title, 21, color, 700)
def xpos(rate):
    return 370 + 49*rate
for tick in range(0,13,2):
    x = xpos(tick)
    line(x, 240, x, 1218, INK if tick == 6 else RULE, 2 if tick == 6 else 1)
    label(x, 228, f"{tick}%", 18, MUTED, anchor="middle")
for i, r in enumerate(rows):
    y = 267+i*37
    a, b = r["rate_ten_pct"], r["rate_full_pct"]
    assert 0 < a < b < 12
    label(38, y+7, r["area"], 20)
    line(xpos(a), y, xpos(b), y, "#a6b8bb", 4)
    dot(xpos(a), y, ORANGE)
    dot(xpos(b), y, TEAL)
    label(xpos(a)-13, y+6, f"{a:.2f}", 17, ORANGE, 700, "end")
    label(xpos(b)+13, y+6, f"{b:.2f}", 17, TEAL, 700)
finish("rates", height, "Dubai Land Department   •   Year to November 2026   •   Other costs excluded   •   Reference line at 6%")

height = 598
begin(height, "Loan term", "A shorter term needs more rent each year",
      "Annual principal and interest on AED 600,000 at 6%  /  Equal monthly payments, AED")
label(39, 214, "Term", 20, MUTED, 700)
label(1016, 214, "Annual payments", 20, MUTED, 700, "end")
for i, years in enumerate((15,20,25)):
    y = 271+i*75
    value = debt(6,60,years)*10000
    label(39, y+7, f"{years} years", 22, INK, 700)
    bar(y, value, 65000, f"{value:,.0f}", 205, 660, ORANGE if years == 15 else TEAL, 32)
label(39, 492, "The shorter loan repays principal faster. The comparison excludes all fees.", 21, MUTED)
finish("term", height, "Taza loan model checked against uae-eibor   •   Nominal rate fixed throughout each example")
