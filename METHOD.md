# Mortgage cash coverage

## Inputs and regulatory context

[Dubai Land Department](https://dubailand.gov.ae/en/open-data/) is the source of the sales, rents and service charge registers in [Taza’s 26 area rows](https://github.com/taza-ae/dubai-net-rental-yields/blob/ab17370480c0d32442c59d27bf37bdb4df4a0802/data/areas.csv). Prices and rents are matched in finished buildings by bedroom category for 1 December 2025 through 30 November 2026. The source gives paired yields weighted by contract count, mainly new leases with renewals where needed. See the [selection rules](https://github.com/taza-ae/dubai-net-rental-yields/blob/ab17370480c0d32442c59d27bf37bdb4df4a0802/METHOD.md). We use the two published yield fields directly. Area counts weight every market equally and do not include a separate city row.

[Central Bank of the UAE mortgage loan regulations](https://rulebook.centralbank.ae/en/rulebook/regulations-regarding-mortgage-loans), Article 3, and [consolidated section](https://rulebook.centralbank.ae/en/entiresection/3844), reviewed 26 December 2026. Investment property LTV ceilings of 60% for expatriates and 65% for UAE nationals and the 25-year maximum term set the upper bounds for these examples. The investment income deduction of at least two months in a debt burden assessment motivates a stress case. The model cannot reproduce a lending decision. The 65% scenario is specific to the UAE national ceiling. The ceilings do not guarantee a loan at those terms.

Taza’s [uae-eibor inputs](https://github.com/taza-ae/uae-eibor/tree/2245282f6e9875358d195f07c48b7fc5bc64c0bd/data) include mortgage rule summaries and 148 payment examples for AED 1 million borrowed. The build validates the rule values and checks all monthly payments to within half a fils plus a numerical tolerance. No observed rate series is used to set loan pricing.

## Equation and units

Let G be the gross yield, N the after-service-charge yield, L the loan share and C any other annual expense allowance. All are percentages of the purchase price, with 6 meaning 6%. Treat price as equal to the lending valuation. Let m be months of gross rent lost.

* Available cash in percentage points of price is H = N − mG/12 − C. A lost month removes 1/12 of **gross** rent, equivalent to holding the service charge fixed. We assume level rent throughout the year.
* For nominal annual rate R in percent, monthly rate i = R/1200, term Y years, annual principal and interest as a percentage of price are D = 12Li ÷ (1 − (1 + i)^(−12Y)). At zero interest D = L/Y. Payments fall at month-end. We keep the rate fixed and ignore fees. Multiply D by 10,000 to get annual AED per million of price.
* A market covers payments when H ≥ D before output rounding. The model solves D = H by bisection over 0% to 100%. Missing rates mean H cannot meet principal repayments at zero interest. A blank does not mean zero. Rounding the two displayed yields bounds H by ±0.005 × (1 + m/12) percentage points under nearest rounding. This test covers display precision only.

## Field guide

For [data.csv](data.csv), L = 60, Y = 25, R = 6, C = 0 unless solving for that parameter.

| Fields | Meaning |
|---|---|
| `area`, `buildings`, `contracts` | Taza market name and matched sample counts |
| `gross_pct`, `after_charge_pct` | G and N |
| `ten_month_cash_pct`, `debt_pct` | H for m = 2, and D |
| `balance_full_aed_per_million`, `balance_ten_aed_per_million` | 10,000 × (H − D) for m = 0 and 2 |
| `max_lost_months` | 12 × (N − D) ÷ G. Blank for shortfall at full collection |
| `rate_full_pct`, `rate_ten_pct` | R solving D = H at m = 0 and 2 |
| `max_ltv_ten_pct` | 100 × H ÷ D evaluated at L = 100, m = 2. Mathematical equality only, uncapped by regulation |

[scenarios.csv](scenarios.csv) crosses L = 50, 60 or 65 with 15, 20 or 25 years, seven whole rates from 3% to 9%, zero to three months of lost rent and C = 0, 0.5 or 1. Each row records D, count covered, bounds on that count from rounding, and the median balance per AED 1 million. [rates.csv](rates.csv) solves the same terms by area with C = 0 and variable R. [samples.csv](samples.csv) applies five minimum building counts at the base terms and reports the median break-even rate and areas covering a 6% loan. Threshold medians use rates stored to five decimals. The figures are scenarios, without forecasts for prices, vacancies, floating rates or returns.

## Rebuild

Run `python3 build.py --check` in the repository root with Python 3.9 or later and no additional packages. The script checks SHA-256 for each bundled CSV against [sources.json](sources.json), rebuilds the tables and SVGs in memory and compares the bytes. Drop `--check` to write them. Run `python3 notebook.py` for a separate calculation from the release files. [records.json](records.json) preserves the order and values of [data.csv](data.csv), with numbers stored as numbers. Missing values in CSV are empty cells. The source manifest pins the public CSVs by revision and digest. The offline build cannot check subsequent changes to publications or service terms.

## Attribution

Original calculations and source tables by Taza, [dubai-net-rental-yields](https://github.com/taza-ae/dubai-net-rental-yields) and [uae-eibor](https://github.com/taza-ae/uae-eibor), are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Taza, Dubai Land Department for the original property records and the Central Bank of the UAE for the regulations. Identify changes. No endorsement is implied.
