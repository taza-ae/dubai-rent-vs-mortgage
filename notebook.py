import csv
from statistics import median

with open("data.csv", encoding="utf-8") as file:
    areas = list(csv.DictReader(file))

# Discount 300 unit payments instead of using the closed-form payment equation.
factor = sum((1 + 0.06/12)**(-m) for m in range(1, 301))
annual = 12 * 600000 / factor
covered = []
for lost in (0, 1, 2):
    count = sum(10000*(float(r["after_charge_pct"]) - lost*float(r["gross_pct"])/12)
                >= annual for r in areas)
    covered.append(count)
    print(lost, "months lost,", count, "areas cover the loan")
assert covered == [23, 22, 17]
assert round(median(float(r["rate_ten_pct"]) for r in areas), 2) == 6.38
