# When does Dubai rent stop covering the mortgage?

Calculate monthly principal and interest on a level-payment loan. Subtract the full annual service charge and any lost gross rent from rent. Solve for the annual loan rate at which the remainder equals twelve payments.

### Main table · 26 rows

Field | Type | Definition
---|---|---
| `area` | string | Taza market area |
| `buildings` | integer | Finished apartment buildings in sample |
| `contracts` | integer | Rental contracts behind the area yield |
| `gross_pct` | number | Gross annual rent as % of price |
| `after_charge_pct` | number | Rent after service charge as % of price |
| `ten_month_cash_pct` | number | After-charge yield less two months of gross rent, % of price |
| `debt_pct` | number | Annual payments as % of price at 60% financed, 25 years, 6% rate |
| `balance_full_aed_per_million` | number | Full rent less service charge and payments per AED 1 million price |
| `balance_ten_aed_per_million` | number | Ten months of rent less annual service charge and payments per AED 1 million price |
| `max_lost_months` | number | Lost rent in equivalent months at cash parity, blank for existing shortfall |
| `rate_full_pct` | number | Annual break-even rate with full rent, 60% financed over 25 years |
| `rate_ten_pct` | number | Annual break-even rate with ten months of rent on same terms |
| `max_ltv_ten_pct` | number | Arithmetic loan share ceiling with ten months of rent at 6% over 25 years, % |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
