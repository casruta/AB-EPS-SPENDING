# Police spending and violent crime in Edmonton

**An analysis of annual public records, 2010–2025**  
14 December 2026 · Edmonton Police Service jurisdiction, with Calgary and Alberta comparisons

[Printable report](output/edmonton-police-spending.pdf) · [Clean data](data/clean/) · [Executed Jupyter notebooks](notebooks/) · [Research protocol](docs/study-protocol.md)

## Abstract

**Edmonton’s violent-crime rate fell in the budget year and again the next year for 4 of 13 police budget increases.** It fell in the budget year in 8 cases and in the following year in 8 cases. These groups overlap. We counted increases in the Edmonton Police Service (EPS) operating budget before adjusting for inflation.

## Executive summary

**The records cannot tell us what another increase would achieve.** Across all 14 budget years with follow-up, 4 had declines in both years. Only one year had a budget cut, a 0.04% drop in 2022. A single cut gives us little basis for comparison.

From 2019 to 2025, actual spending per resident fell 6.3% after inflation and the violent-crime rate rose 7.2%. Across the full study period, growth in spending per resident had little relationship with the following year’s change in violent crime.

## How to read the numbers

A **budget** is the amount approved. **Spending** is what EPS actually spent on operations. **Real spending per resident** converts those expenses to 2025 Canadian dollars using Edmonton consumer prices, then divides by the population EPS served. We use 2019 as the last full year before the pandemic and 2010–2025 for the longer record.

A **crime rate** counts incidents recorded by police per 100,000 residents. It can fall even when police record more incidents if the population grows faster. A **slowdown** can mean a smaller rise or an outright fall. [Definitions and coverage](data/metadata/crime/data_dictionary.md) · [Financial records](review/spending.md)

## 1. Did police spending keep pace with prices and population growth?

**No. Edmonton spent about $33 less per resident in 2025 than in 2019**, after inflation. Total EPS operating spending rose 35.0% in current dollars and 13.4% after inflation. The population served grew 21.0%. Spending per resident rose 11.6% in current dollars but fell 6.3% in 2025 dollars, from $525 to $492. [Spending, population and crime endpoints](output/tables/readme_1_endpoints.csv)

![Total spending rose faster than prices but more slowly than prices and population combined. Sworn officers per resident fell 9.6%.](figures/00-spending.png)

**Figure 1. What changed between 2019 and 2025?** Sworn staffing rose from 1,885 to 2,062 full-time equivalents. With the same population used for crime rates, that works out to 184.2 officers per 100,000 residents in 2019 and 166.5 in 2025, a 9.6% decline. [Chart data](output/tables/fig0_spending.csv) · [EPS accounts](review/spending.md) · [Consumer prices](https://doi.org/10.25318/1810000501-eng) · [Officer counts](https://doi.org/10.25318/3510007701-eng)

**What would it have taken to match 2019?** Matching the 2019 ratios in 2025 would have required **$40.93 million more** in operating spending and about **219 more sworn officers**. These benchmarks hold the 2019 ratios constant. [Calculations](output/tables/eps_benchmarks.csv) · [Population and staffing definitions](review/prices-and-personnel.md)

**Where did the latest increase go?** Personnel accounted for **96.9%** of the 2024–2025 rise in operating spending. [EPS financial summary](https://2025.epsannualreport.ca/) · [Expense detail](data/clean/spending_operating_details.csv)

## 2. Which crime rates rose or fell from 2019 to 2025?

**Edmonton’s violent-crime rate rose 7.2%, while its nonviolent rate fell 27.9%.** Violent incidents rose faster than the rate because the population grew.

![Edmonton’s violent-crime rate ended 7.2% above its 2019 level. Real spending per resident and nonviolent crime ended below their 2019 levels.](figures/01-edmonton-trends.png)

**Figure 2. How far was each year from 2019?** Zero means the measure equalled its 2019 value. The lines show the full 2010–2025 record. [Chart data](output/tables/fig1_trends.csv) · [EPS accounts](review/spending.md) · [Crime records](https://doi.org/10.25318/3510018301-eng) · [Prices](https://doi.org/10.25318/1810000501-eng)

Nonviolent crime includes property and other Criminal Code offences and excludes traffic, drug and other federal offences. Property crime accounted for about two-thirds of the overall decline, though the nonviolent rate rose in 2025. [Annual rates](data/clean/crime_service_year.csv)

Frequency and severity can also move in opposite directions. Edmonton’s violent Crime Severity Index, which gives more weight to serious offences, rose 3.2% in 2025. [Severity series](https://doi.org/10.25318/3510019001-eng) · [EPS year-end comparison](https://www.edmontonpolice.ca/News/MediaReleases/2025crimedataJul29)

## 3. Which offences contributed most to the rise in the violent-crime rate?

**Level 1 and level 2 assaults accounted for 92% of the net increase** in the violent-crime rate from 2019 to 2025. The two rates together rose by 85.50 incidents per 100,000 residents. The overall rate rose by 92.88 after declines in robbery and other offences offset some increases.

**What do the levels mean?** [Statistics Canada](https://www23.statcan.gc.ca/imdb/p3VD.pl?CLV=1&CPV=1.1&CST=01012015&CVD=257742&D=1&Function=getVD&MLV=3&TVD=257740) uses these labels nationally to group police reports. The Criminal Code describes the offences without numbering them by level.

- **Level 1** means common assault ([section 266](https://laws-lois.justice.gc.ca/eng/acts/C-46/section-266.html)). An example is deliberately shoving someone without their consent and causing no injury.
- **Level 2** covers assault involving bodily harm, choking, suffocation or strangulation. It also includes carrying, using or threatening to use a weapon or imitation weapon during an assault ([section 267](https://laws-lois.justice.gc.ca/eng/acts/C-46/section-267.html)).

**Which offences grew faster?** Police recorded 36.3% more level 1 assaults and 37.9% more level 2 assaults. After accounting for population growth, the rates rose 12.7% and 14.0%. Extortion reports doubled from 141 to 282. Its rate rose 65.2%, adding 8.99 incidents per 100,000 residents compared with 51.17 for level 1 assault.

![Rates for 23 offences in 2019 and 2025, ranked by the difference per 100,000. Common assault contributed the most. Extortion grew faster in percentage terms.](figures/02-violence-mix.png)

**Figure 3. Changes in incidents per 100,000 residents.** The bars show how much each offence added to or subtracted from the overall rate. Growth compares each change with its own 2019 rate. Small starting counts can produce large percentages. Published rates are rounded separately. [Chart data](output/tables/fig2_violence_mix.csv) · [Selected offences, including homicide](data/clean/crime_selected_offences.csv) · [Offence definitions and rates](https://doi.org/10.25318/3510018301-eng)

## 4. Did violent crime fall after a budget increase?

**After 7 of 13 increases, the rate ended below where it started.** A decline in one year can outweigh a rise in the other. The four budget years with consecutive declines were 2013, 2019, 2020 and 2024.

![Annual percentage changes in Edmonton’s nominal budget, inflation-adjusted budget and violent-crime rate, 2011–2025.](figures/03-crime-after-budget-increases.png)

**Figure 4. Every row compares the budget year with the previous year.** The budget is the total approved gross operating budget. The crime rate is police-reported violent incidents per 100,000 residents. [Annual data](output/tables/budget_and_crime_by_year.csv) · [Budgets](review/spending.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

For example, the violent-crime rate fell 2.37% in 2024 and another 2.51% in 2025. That left it 4.82% below its 2023 level. The chart includes 2025. The two-year counts stop at the 2024 budget because the study ends in 2025.

After adjusting for inflation and population, the budget rose in 9 years with follow-up. The violent-crime rate fell in both years in 4 of those cases. The [annual decline counts](output/tables/readme_2_budget_declines.csv) cover violent and nonviolent crime under different budget measures. The [outcome counts](output/tables/increase_outcomes.csv) also compare years when actual inflation-adjusted spending per resident rose.

## 5. Did faster spending growth precede slower growth in violent crime?

**There was little relationship the following year.** The correlation was −0.05 across 14 pairs of annual changes. In the same year, faster growth in real spending per resident tended to coincide with slower growth in the violent-crime rate (−0.71 across 15 pairs).

![Faster spending growth tended to coincide with slower growth in the violent-crime rate. The following-year pattern is nearly flat. The 2022 spending change stands out.](figures/04-spending-and-violence.png)

**Figure 5. Each dot pairs a spending change with the same-year or following-year crime-rate change.** The axes use log changes, which approximate percentage changes. Shading shows the approximate 95% interval for the fitted relationship. [Plotted pairs](output/tables/fig3_pairs.csv) · [Annual estimates](output/tables/associations.csv) · [EPS records](review/spending.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

**The same-year result is sensitive to 2022.** Removing the 2022 spending change weakens the same-year correlation to −0.34. Reversing the order to compare crime growth with the next year’s spending growth also shows little relationship (−0.05). [Sensitivity checks](output/tables/additional_checks.csv)

The estimated next-year relationship is consistent with faster or slower crime-rate growth. [Calculation and uncertainty](docs/reproduction.md#crime-and-spending-correlations)

## 6. When violence was rising, was a slowdown more common if spending rose?

**No difference appeared in these six cases.** The violent-crime rate grew more slowly or fell the next year in **3 of 3** cases when real spending per resident rose and **3 of 3** when it fell. In each group the rate actually declined twice.

![Six years of rising violent-crime rates grouped by spending direction. In each group two rates fell the following year and one continued to rise more slowly.](figures/05-slowdowns.png)

**Figure 6. A slowdown can be a smaller increase or a decline.** The rate rose more slowly in 2018 than in 2017. [All six cases](output/tables/readme_3_slowdowns.csv) · [EPS accounts](review/spending.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

We selected years when violence was already rising. Unusually large increases often give way to more typical changes the next year, a pattern called **regression to the mean**. With three cases per group, the comparison is inconclusive. [All eligible years](output/tables/growth_episodes.csv) · [Cases where crime rose before spending changed](output/tables/prior_rising_crime.csv)

## 7. Did Calgary see the same changes as Edmonton?

**Real police spending per resident fell in both cities from 2019 to 2025. Violent-crime rates moved in opposite directions.** Nonviolent crime rates fell in both cities.

![Real spending per resident fell 6.3% in Edmonton and 9.6% in Calgary. Violent-crime rates moved in opposite directions.](figures/06-city-comparison.png)

**Figure 7. Each city compared with its own 2019 starting point.** We use each service’s population and local consumer prices. Calgary lacks a comparable 2022 expense figure, so annual spending comparisons skip changes that require it. Both endpoint years are available. [Chart data](output/tables/readme_4_geographies.csv) · [City accounts](review/comparison.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

Calgary had different crime trends going into 2019. Its violent-crime rate rose much faster than Edmonton’s between 2010 and 2019. This makes Calgary a useful comparison but a poor guide to what would have happened under a different Edmonton budget. [Comparison evidence](review/comparison.md)

**How did Alberta compare?** The provincial violent-crime rate rose. Combined provincial and local police spending per resident fell in real terms, while spending under the narrower provincial contract policing and oversight program rose. [Provincial accounts](data/clean/province_annual.csv) · [Contract program](data/clean/province_contract_actual.csv) · [Accounting definitions](docs/sources.md)

## What can council learn before the next budget vote?

- **What will the increase buy?** Separate pay and benefit increases for existing staff from new positions. Record when those positions are filled and how many additional patrol or investigative hours they provide.
- **Which outcome should change, and by when?** State the offence, area, starting rate and follow-up period in advance. Track incident counts alongside rates, especially where the population is growing.
- **What would have happened without the change?** Where a program starts in stages, compare similar areas with similar prior trends and different start dates. Check for changes in reporting and for displacement to nearby areas.

[Local evaluation evidence](review/context.md) · [Study design](docs/study-protocol.md)

## Detailed results and checks

**Does the starting year matter?** Real spending per resident fell 5.7% from 2018 to 2025 but rose 3.9% from 2010 to 2025. Comparing the 2017–2019 and 2023–2025 annual averages, real spending per resident fell 8.1% and the violent-crime rate rose 9.3%. The earlier years cross changes in police reporting and service boundaries. [Alternative periods and annual changes](output/tables/baseline_windows.csv) · [Comparison review](review/comparisons.md) · [Verified figures](headlines.txt) · [Calculation records](claims.json)

The [full results](output/tables/) include [checks for influential years and fiscal-year alignment](output/tables/additional_checks.csv), the [complete model estimates](output/tables/associations.csv), and the [geographic comparison and pair counts](output/tables/readme_4_geographies.csv). The three Alberta spending series use the same provincial crime rate. Municipal grants are a financing flow already reflected in consolidated accounts. [Provincial accounting scope](docs/sources.md)

## Evidence from other studies

A [study of Canadian cities](https://doi.org/10.3138/cpp.2022-050) also found a weak next-year relationship for Edmonton, using the overall Crime Severity Index and an earlier period. Research on hiring and targeted patrols examines more specific interventions than citywide budget changes. The [evidence review](review/literature.md) gives effect estimates, study designs and limits on applying them to Edmonton. [Evidence matrix](data/metadata/literature.csv) · [Search and screening](review/literature-screening.md)

## Limits of the annual records

- **The recorded crime rate depends on reporting and coverage.** Recording rules changed in 2018, EPS took on an annexed area in 2019, and referrals from northern Alberta affected how certain offences were recorded in 2023 and 2024. [Reporting and boundary records](review/context.md)
- **Spending and crime can affect each other.** Rising crime can trigger funding, and funding can precede deployment. Calgary’s different prior trend makes it difficult to estimate what would have happened under another Edmonton budget. [Comparison evidence](review/comparison.md)
- **The estimates use a short, overlapping series.** Adjacent years share observations, the intervals are descriptive, and expense definitions vary across financial sources. [Reproduction and sensitivity checks](docs/reproduction.md) · [Independent audit](review/independent-audit.md)

## Sources and replication

The primary data publishers are the City of Edmonton, Edmonton Police Service and Commission, Calgary Police Service, the Government of Alberta and Statistics Canada. The individual source cells, release dates, definitions and reconciliation notes are linked below. The study uses official data available by **10 December 2026**. No 2026 partial-year crime observations or budget projections enter the models.

- [Annual analysis data](data/clean/matched_annual_panel.csv), [clean datasets](data/clean/) and [source register](docs/sources.md).
- [Notebook 1, source cleaning and validation](notebooks/01-source-cleaning.ipynb), [Notebook 2, trends and offence composition](notebooks/02-levels-and-offences.ipynb) and [Notebook 3, correlations and slowdowns](notebooks/03-associations-and-slowdowns.ipynb).
- [Reproduction instructions](docs/reproduction.md), [complete results tables](output/tables/), [model code](scripts/analyse.py) and [protocol with dated amendments](docs/study-protocol.md).
- [Publication and verification plan](docs/publication-plan.md), [independent numerical audit](review/independent-audit.md), [literature verification](review/literature-verification.md) and [Calgary replication](review/comparison.md). AI-assisted research teams prepared the data and evidence review. A separate implementation checked the core calculations against source records. The report has not undergone external peer review.
