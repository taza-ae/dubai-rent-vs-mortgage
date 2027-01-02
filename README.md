<p align="center"><a href="https://taza.ae/research/studies/dubai-rent-vs-mortgage/?utm_source=github&utm_medium=referral&utm_campaign=dubai-rent-vs-mortgage&utm_content=cover"><img src="cover.jpg" alt="At 6% over 25 years with 60% financed, rent after service charges covers scheduled payments in 23 of 26 Dubai area averages with all twelve months collected. With two months of gross rent lost, 17 still cover the payments before other costs." width="100%"></a></p>

# When does Dubai rent stop covering the mortgage?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669641.svg)](https://doi.org/10.5281/zenodo.25669641) &nbsp; **Apartment yields for December 2025 to November 2026 · Illustrative fixed-rate loans** · [Read the study on Taza](https://taza.ae/research/studies/dubai-rent-vs-mortgage/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-rent-vs-mortgage/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-rent-vs-mortgage) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**Two months without rent leave just AED 110 a year between the average yield in Jumeirah Lakes Towers and the payments on a hypothetical Dubai investment mortgage for every AED 1 million of purchase price.** At the same price and on the same loan terms, the figure in Jumeirah Village Circle is about AED 2,727. In Dubai Marina there is a shortfall of about AED 6,923.

The comparison assumes a loan for 60% of the price, a 25-year term and a fixed nominal rate of 6%. The full annual service charge still comes out of the rent. Repairs, management, insurance and other costs have yet to come out of those balances.

Across 26 Dubai apartment markets, **23 area averages cover the scheduled payments with a full year of rent. Take away two months of gross rent and that number falls to 17.** Add another AED 5,000 a year in costs per AED 1 million of price and just ten clear the line at the precision of the published yields.

[Compare all 26 areas](data.csv) · [Rates at cash break-even](rates.csv) · [756 loan and cost scenarios](scenarios.csv) · [Sample checks](samples.csv) · [Method and definitions](METHOD.md)

![At 60% financing over 25 years, 23 of 26 area averages cover a 6% loan with full rent and 17 with ten months of rent. At an 8% rate the counts fall to 19 and two.](chart.svg)

## The mortgage payment in units of rent

On a purchase of AED 1 million, borrowing 60% means a loan of AED 600,000. Monthly principal and interest come to about AED 3,866 at 6% over 25 years. The twelve payments add to **AED 46,390**, or **4.639% of the purchase price**. That is the annual cash hurdle the rent needs to clear.

A comparison with the 6% loan rate alone would miss two things. The loan covers only part of the price, and each payment repays some principal as well as interest. The principal portion builds equity while still requiring cash from the owner.

Here is the calculation for Jumeirah Lakes Towers using the published area averages for the year to 30 November 2026. The example scales those averages to AED 1 million to make the arithmetic visible. It is no claim about which flat that sum could buy.

| Annual amounts per AED 1 million of price | All rent collected | Two months lost |
|---|---:|---:|
| Gross rent collected | 69,000 | 57,500 |
| Less annual service charge implied by the two yields | −11,000 | −11,000 |
| Available for mortgage payments | 58,000 | 46,500 |
| Principal and interest | −46,390 | −46,390 |
| **Balance before other costs** | **+11,610** | **+110** |

The gross yield in the sample was 6.90% and the yield after the charge was 5.80%. Two months without rent cost one sixth of the gross figure, or AED 11,500. Deducting one sixth of the after-charge figure instead would overstate the remaining cash by about AED 1,833. The service charge does not disappear when a tenant leaves.

## At what rate do the payments use up the rent?

For each area we solved the loan calculation backwards. Holding the term and borrowed share fixed, we raised the rate until twelve equal monthly payments used all the available rent. With full collections the median threshold across areas was **8.92%**. With one month lost it fell to **7.68%** and with two to **6.38%**.

A market’s threshold can move for reasons unrelated to its borrowing terms. Two areas can show similar rent after service charges but lose different sums during a vacancy. DAMAC Hills had a slightly higher after-charge yield than Jumeirah Lakes Towers, 5.85% against 5.80%. Its gross yield was also higher, so two lost months removed more rent. That switched their order and put the two areas on opposite sides of the 6% payment line.

![Annual loan rates at cash break-even in all 26 areas. Losing two months of gross rent lowers every threshold while the service charge stays fixed.](rates.svg)

| Selected market area | Buildings | Rate with full rent | Rate with ten months | Annual balance at 6% with ten months, AED per million |
|---|---:|---:|---:|---:|
| Dubai Silicon Oasis | 43 | 10.91% | 8.08% | +9,577 |
| Dubai Sports City | 35 | 10.41% | 7.58% | +7,210 |
| Jumeirah Village Circle | 110 | 9.22% | 6.61% | +2,727 |
| Jumeirah Lakes Towers | 33 | 8.50% | 6.03% | +110 |
| DAMAC Hills | 7 | 8.61% | 5.93% | −290 |
| Business Bay | 50 | 7.60% | 5.19% | −3,506 |
| Dubai Marina | 41 | 6.63% | 4.36% | −6,923 |
| Downtown Dubai | 19 | 5.77% | 3.64% | −9,806 |
| Palm Jumeirah | 8 | 4.30% | 2.12% | −15,456 |

These figures describe a cash threshold under stated assumptions. They offer no forecast of mortgage pricing. A change in the rent, service charge, loan amount, remaining term or other expenses moves the threshold. The area with the highest ten-month threshold in this sample had 43 buildings. The second, Dubai Studio City, had six.

## How loan size and term change the result

The [Central Bank of the UAE mortgage regulations, Article 3](https://rulebook.centralbank.ae/en/rulebook/regulations-regarding-mortgage-loans) distinguish investment properties from first owner-occupied homes. For the investment category, the loan-to-value ceilings are 60% for expatriates and 65% for UAE nationals. The maximum loan term is 25 years. Our base case uses 60% of the purchase price and assumes that price equals the value used for lending.

The 65% column below tests the higher ceiling for a UAE national. Reducing the share financed to 50% means putting up another AED 100,000 per AED 1 million relative to the base case. This lowers annual payments but also commits more of the owner’s money.

| Loan term at 6% | 50% financed | 60% financed | 65% financed |
|---|---:|---:|---:|
| 15 years | 11 of 26 | 0 of 26 | 0 of 26 |
| 20 years | 20 of 26 | 10 of 26 | 1 of 26 |
| 25 years | 23 of 26 | 17 of 26 | 11 of 26 |

Each cell counts the area averages covering all scheduled payments with ten months of gross rent and the annual service charge. The effect of shortening the loan can be as large as the effect of losing rent. At 60% financing, moving from 25 years to 20 increases payments by about AED 5,193 per year for each AED 1 million of price. Seven area averages drop below the line.

![The same AED 600,000 loan at 6% costs AED 60,758 in annual payments over 15 years, AED 51,583 over 20 and AED 46,390 over 25.](term.svg)

A longer loan has smaller scheduled payments and takes longer to retire the debt. Total interest over its life can be higher. The comparison here asks what the first twelve payments require. It leaves out the value of the remaining loan balance when the property is sold.

## What happens when the owner pays for repairs?

We cannot recover an owner’s actual repair bill from rent and sale aggregates. Instead we add a transparent allowance and show where it changes the result. At 6% with 60% financing over 25 years, the median annual balance across areas with ten months of rent is about AED 1,694 per AED 1 million before additional costs.

| Other costs per AED 1 million each year | Areas covering payments with full rent | With ten months | Median ten-month balance, AED |
|---|---:|---:|---:|
| None | 23 | 17 | +1,694 |
| 5,000 | 22 | 10 | −3,306 |
| 10,000 | 18 | 0 | −8,306 |

The allowances are sensitivity tests. Actual management fees may depend on rent, and a large repair can arrive in one month. These examples spread the allowance over a year and keep it fixed as a share of price. They omit purchase taxes and fees, finance charges beyond principal and interest, resale costs and the opportunity cost of equity.

## How stable are the counts?

**Does rounding matter?** The two source yields are given to 0.01 percentage point. Allow each to move independently by half that step in either direction. The ten-month count at the base loan terms stays at 17. With the AED 5,000 allowance it can be 10 or 11. A few dirhams either way can change an area’s classification when its balance is close to zero.

**What if we keep only the better represented markets?** Requiring at least 20 buildings leaves nine areas. All nine cover the payments with full rent and seven with ten months. The median ten-month break-even rate becomes 6.61%. The [sample checks](samples.csv) repeat this at five minimum building counts. Changing the cutoff also changes which areas we are describing.

**Why test two months without rent?** The [central bank rules on debt burden](https://rulebook.centralbank.ae/en/entiresection/3844) require lenders to deduct at least two months of rental income when assessing an investment property borrower’s debt burden. We use that interval as one scenario alongside zero, one and three months. Our calculation compares property cash with payments. A bank assesses the borrower, including income, obligations, rate stress and its own lending requirements. Neither two months of actual vacancy nor loan eligibility can be inferred here.

## Where the yields come from

[Taza’s matched rental yield study](https://github.com/taza-ae/dubai-net-rental-yields/blob/ab17370480c0d32442c59d27bf37bdb4df4a0802/METHOD.md) uses [Dubai Land Department open records](https://dubailand.gov.ae/en/open-data/) of sales, leases and service charges. It matches rent and sale prices within a finished apartment building and bedroom category. It averages those yields using rental contract counts. Areas must have at least five buildings and 100 contracts. These 26 area rows account for 609 buildings and 55,298 rental contracts.

We give each area one vote in the counts. A result of 17 out of 26 cannot be translated into a fraction of apartments that pay for themselves. Buildings within one market can differ materially. A positive annual balance also says little about the timing of cash when rent arrives by cheque and the bank collects monthly. See [METHOD.md](METHOD.md) for the complete equations and tests. The estimates are illustrative and provide no investment or lending advice.

## بالعربية

<p dir="rtl" lang="ar">إذا موّل المشتري ٦٠٪ من قيمة شقة في دبي بقرض لمدة ٢٥ عاماً وبفائدة سنوية ثابتة قدرها ٦٪، فإن متوسط الإيجار بعد رسوم الخدمات يغطي الأقساط في ٢٣ منطقة من أصل ٢٦ عند تحصيل إيجار السنة كاملة. وينخفض العدد إلى ١٧ منطقة عند فقدان إيجار شهرين مع بقاء رسوم الخدمات السنوية كاملة، وإلى ١٠ مناطق عند إضافة مصاريف سنوية قدرها ٥ آلاف درهم لكل مليون درهم من سعر الشراء.</p>

<p dir="rtl" lang="ar">بلغ وسيط سعر الفائدة الذي تتساوى عنده الأقساط والإيجار المتاح في المناطق المدروسة ٨٫٩٢٪ مع تحصيل إيجار سنة كاملة و٦٫٣٨٪ مع تحصيل إيجار عشرة أشهر. تستند المقارنة إلى متوسطات السنة المنتهية في نوفمبر ٢٠٢٦، ولا تحدد عائد شقة بعينها أو أهلية صاحبها للحصول على قرض.</p>

## What is in this release

Which loan rate would use up the rent after service charges and a gap between tenants? [Open the tool](https://taza-ae-dubai-data-desk.static.hf.space/dubai-rent-vs-mortgage/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-rent-vs-mortgage/dubai-rent-vs-mortgage.zip) includes an offline copy in `explore.html`.

**Main table · 26 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [rates.csv](rates.csv) · 936 rows
- [samples.csv](samples.csv) · 15 rows
- [scenarios.csv](scenarios.csv) · 756 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Chart](chart.svg) · [Rates](rates.svg) · [Term](term.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="When does Dubai rent stop covering the mortgage?" src="https://taza.ae/research/desk/dubai-rent-vs-mortgage/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-rent-vs-mortgage/">Taza Research (taza.ae)</a> · When does Dubai rent stop covering the mortgage?<br>Data from Dubai Land Department · Taza rental yields · Central Bank of the UAE.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-rent-vs-mortgage/), “When does Dubai rent stop covering the mortgage?” v1.0.0. Data from Dubai Land Department · Taza rental yields · Central Bank of the UAE. https://doi.org/10.5281/zenodo.25669641

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [Dubai monthly rent payments. What does zero interest cost?](https://github.com/taza-ae/dubai-monthly-rent-payments)
- [Dubai home prices in 19 currencies](https://github.com/taza-ae/dubai-home-prices-in-foreign-currencies)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
