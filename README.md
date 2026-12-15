# How does police spending relate to violent crime in Edmonton?

## Abstract

**In Edmonton from 2010 to 2025, annual changes in police spending per resident after inflation showed little relationship with changes in the violent-crime rate a year later.**

We compared changes in Edmonton’s approved police budget with changes in the violent-crime rate in the budget year and the next year. We also measured how closely actual spending and crime rates moved together and compared the results for Edmonton, Calgary and Alberta.

## Key findings

- From 2019 to 2025, Edmonton’s police spending per resident fell 6.3% after inflation.
- Over the same period, the violent-crime rate rose 7.2% and the nonviolent-crime rate fell 27.9%.
- Edmonton’s violent-crime rate fell in both the budget year and the following year for 4 of 13 police budget increases before inflation.

## Introduction

A budget increase can coincide with a drop in crime, a slower increase or a faster increase. We tracked each outcome separately. For example, if a rate grows by 7% one year and 1% the next, it is still rising even though its growth has slowed.

The analysis covers the area served by the Edmonton Police Service (EPS) from 2010 to 2025. It distinguishes the amount council approved from the amount the police service spent and compares the timing of changes in each series.

## Data sources

We used official records available by **10 December 2026** from the City of Edmonton, Edmonton Police Service, Edmonton Police Commission, Calgary Police Service, the Government of Alberta and Statistics Canada. We excluded partial crime figures for 2026 and projected budgets.

We matched the police service records to Statistics Canada’s annual crime rates by service and year. For each comparison we used the population of the area the service covered that year. EPS began policing an annexed area in 2019. [Reporting and boundary records](review/context.md)

## Statistical methods

The **budget** is what Edmonton approved for police operations, while **spending** is what the Edmonton Police Service (EPS) actually spent. To calculate **real spending per resident**, we use Edmonton consumer prices to express each year’s spending in 2025 Canadian dollars. We then divide by the population EPS served that year.

A **crime rate** is the number of incidents police recorded per 100,000 residents. If the population grows faster than the number of incidents, the rate falls even though police record more incidents. We use 2019 as a starting point because it was the last full year before the pandemic. [Definitions and coverage](data/metadata/crime/data_dictionary.md) · [Financial records](review/spending.md)

**Staffing and spending benchmarks** use the population EPS served in 2025. We multiplied that population by the 2019 spending per resident in 2025 dollars, then subtracted actual 2025 spending. For staffing, we repeated the calculation using sworn full-time equivalents per resident and subtracted the 2025 officer count.

**Percentage changes** use the earlier value as the denominator. We subtract that value from the later one, divide by the earlier value and multiply by 100. For year-over-year changes we use the preceding year. For a comparison with 2019 we keep the denominator fixed at its 2019 value.

**Offence contributions** measure how much each category added to or subtracted from the overall change in the violent-crime rate. We subtract each category’s 2019 rate from its 2025 rate. To express its contribution as a share, we divide that difference by the net change in the total rate and multiply by 100.

**Budget comparisons** cover every increase from 2011 through 2024. We compare the violent-crime rate in the budget year with the previous year’s rate, then the following year’s rate with the budget year’s rate. We also compare the years immediately before and after each increase to measure the net change over two years.

**Pearson correlations** measure how closely two series move together. For each series we took the natural logarithm of the ratio of each year’s value to the previous year’s value. Multiplying this change by 100 approximates the percentage change. We paired each annual change in real spending per resident with the change in the violent-crime rate in the same year, then repeated the calculation with crime one year later. A negative correlation means larger spending increases tended to coincide with smaller increases or larger declines in crime. A value near zero indicates little linear association. These comparisons describe timing and do not establish causation.

**Growth comparisons** start with years when the violent-crime rate rose. We grouped those years by whether real spending per resident rose or fell, then counted how often crime fell or rose more slowly the next year in each group. [All eligible years](output/tables/growth_episodes.csv) · [Cases where crime rose before spending changed](output/tables/prior_rising_crime.csv)

## Results

### Spending per resident

**After inflation, Edmonton spent about $33 less on policing per resident in 2025 than in 2019.** Total spending rose 35.0% before inflation and 13.4% after inflation. The population EPS served grew 21.0%, outpacing the increase in spending after inflation. Spending per resident rose 11.6% before inflation but fell 6.3% after inflation, from $525 to $492 in 2025 dollars. [Spending, population and crime in 2019 and 2025](output/tables/readme_1_endpoints.csv)

![From 2019 to 2025, Edmonton’s population grew faster than inflation-adjusted police spending and the number of sworn officers. Spending per resident fell 6.3% after inflation, and officers per 100,000 residents fell 9.6%.](figures/00-spending.png)

**Figure 1. Edmonton’s population grew faster than police staffing and inflation-adjusted spending.** The bars compare 2025 with 2019. The Edmonton Police Service increased sworn staffing from 1,885 to 2,062 full-time equivalents. Over the same period, the number of officers per 100,000 residents fell from 184.2 to 166.5, a drop of 9.6%. [Chart data](output/tables/fig0_spending.csv) · [EPS accounts](review/spending.md) · [Consumer prices](https://doi.org/10.25318/1810000501-eng) · [Officer counts](https://doi.org/10.25318/3510007701-eng)

In 2025, EPS would have needed another **$40.93 million** to match the purchasing power of its 2019 spending per resident. Matching the number of sworn officers per resident would have required the equivalent of about **219 additional full-time officers**. These comparisons do not establish how many officers Edmonton needs. [Calculations](output/tables/eps_benchmarks.csv) · [Population and staffing definitions](review/prices-and-personnel.md)

**Personnel costs accounted for 96.9% of the increase in EPS operating expenses from 2024 to 2025.** [EPS financial summary](https://2025.epsannualreport.ca/) · [Expense detail](data/clean/spending_operating_details.csv)

### Crime rates, 2019–2025

**Edmonton’s violent-crime rate rose 7.2% from 2019 to 2025, while its nonviolent-crime rate fell 27.9%.** Police recorded 29.7% more violent incidents. The rate grew more slowly than the number of incidents because the population also grew.

![The chart compares each year from 2010 to 2025 with 2019. In 2025, compared with 2019, the violent-crime rate was 7.2% higher, the nonviolent-crime rate was 27.9% lower and inflation-adjusted police spending per resident was 6.3% lower.](figures/01-edmonton-trends.png)

**Figure 2. In 2025, Edmonton’s violent-crime rate exceeded its 2019 level while the nonviolent-crime rate and real spending per resident were lower.** The lines track inflation-adjusted police spending per resident and the rates of violent and nonviolent crime per 100,000 residents. For each year from 2010 to 2025, the chart shows the percentage difference from each figure’s 2019 value. At 0%, the value matched its 2019 level. The shading marks the first two years of the pandemic. Edmonton’s violent-crime rate fell from 2024 to 2025 but remained 7.2% above its 2019 level. [Chart data](output/tables/fig1_trends.csv) · [EPS accounts](review/spending.md) · [Crime records](https://doi.org/10.25318/3510018301-eng) · [Prices](https://doi.org/10.25318/1810000501-eng)

The drop in property crime accounted for about two-thirds of the decline in the nonviolent-crime rate between 2019 and 2025. The nonviolent-crime rate rose between 2024 and 2025. We count property crime and other nonviolent Criminal Code offences. We exclude traffic offences, drug offences and offences under other federal laws. [Annual rates](data/clean/crime_service_year.csv)

From 2024 to 2025, Edmonton’s violent-crime rate fell, but its Violent Crime Severity Index rose 3.2%. The index gives more weight to serious offences, so the index can rise even when the number of incidents per resident falls. [Severity series](https://doi.org/10.25318/3510019001-eng) · [EPS year-end comparison](https://www.edmontonpolice.ca/News/MediaReleases/2025crimedataJul29)

### Offences driving the increase

**Level 1 and level 2 assaults accounted for 92% of the net rise in Edmonton’s violent-crime rate from 2019 to 2025.** Together, the two assault rates rose by 85.50 incidents per 100,000 residents. The overall rate rose by 92.88 incidents per 100,000 after declines in robbery and other offences offset some of the increases.

[Statistics Canada](https://www23.statcan.gc.ca/imdb/p3VD.pl?CLV=1&CPV=1.1&CST=01012015&CVD=257742&D=1&Function=getVD&MLV=3&TVD=257740) groups police reports of assault by level across Canada. The Criminal Code describes the offences without numbering them by level.

- **Level 1** means common assault ([section 266](https://laws-lois.justice.gc.ca/eng/acts/C-46/section-266.html)). An example is deliberately shoving someone without their consent and causing no injury.
- **Level 2** covers assault involving bodily harm, choking, suffocation or strangulation. It also includes carrying, using or threatening to use a weapon or imitation weapon during an assault ([section 267](https://laws-lois.justice.gc.ca/eng/acts/C-46/section-267.html)).

Common assault contributed more to the increase than extortion because it was much more frequent in 2019. By 2025, police recorded 36.3% more level 1 assaults and 37.9% more level 2 assaults. The corresponding rates rose 12.7% and 14.0%. Extortion reports doubled from 141 to 282. Common assault added 51.17 incidents per 100,000 residents, nearly six times the increase for extortion. Small starting counts can produce large percentage changes.

![Among 23 categories of violent crime in Edmonton, common assault added the most incidents per 100,000 residents between 2019 and 2025. Robbery showed the largest decline in incidents per 100,000.](figures/02-violence-mix.png)

**Figure 3. Common assault added the most incidents per 100,000 Edmonton residents from 2019 to 2025.** The bars show the change in reported incidents per 100,000 residents from 2019 to 2025. The last column shows the percentage change from each offence’s 2019 rate. For example, the extortion rate rose from 13.78 to 22.77 per 100,000 residents. That increase of 8.99 represents 65.2% growth. “Other violent offences” is short for Statistics Canada’s “Total other violent violations” (code 180). [Chart data](output/tables/fig2_violence_mix.csv) · [Selected offences, including homicide](data/clean/crime_selected_offences.csv) · [Offence definitions and rates](https://doi.org/10.25318/3510018301-eng)

### Crime after budget increases

Edmonton raised its police operating budget every year from 2011 to 2024 except 2022, when it cut the budget by 0.04%. The violent-crime rate fell in 8 of the 13 years with an increase and in 8 of the 13 following years. Four cases appear in both counts.

**In 7 of 13 cases, the violent-crime rate was lower the year after a budget increase than the year before it.** A decline in one year can outweigh a rise in the other. The rate fell in both years only for the budget increases in 2013, 2019, 2020 and 2024.

![The chart compares annual percentage changes in Edmonton’s police budget before and after inflation with changes in the violent-crime rate from 2011 to 2025. The budget rose in 2024 and 2025 while the violent-crime rate fell.](figures/03-crime-after-budget-increases.png)

**Figure 4. Edmonton’s police budget rose in 2024 and 2025 while its violent-crime rate fell.** Each row from 2011 to 2025 compares the approved operating budget and reported violent incidents per 100,000 residents with the previous year. In 2024, the budget grew 11.52% before inflation and 8.52% after inflation. The violent-crime rate fell 2.37% that year. [Annual data](output/tables/budget_and_crime_by_year.csv) · [Budgets](review/spending.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

Edmonton’s violent-crime rate fell another 2.51% in 2025. By 2025, the rate was 4.82% below its 2023 level. The 2024 budget is the last one we can assess over both years because the records end in 2025.

Edmonton’s violent-crime rate fell in two consecutive years in 4 of the 9 cases when the budget per resident rose after inflation from 2011 to 2024. These 9 budget increases occurred over 14 years. The [annual decline counts](output/tables/readme_2_budget_declines.csv) cover violent and nonviolent crime under different budget measures. The [outcome counts](output/tables/increase_outcomes.csv) also compare years when actual inflation-adjusted spending per resident rose.

### Spending and next-year crime

**We found little connection between annual changes in inflation-adjusted police spending per resident and the following year’s change in Edmonton’s violent-crime rate.**

![In Edmonton, faster growth in inflation-adjusted police spending per resident tended to coincide with slower growth in the violent-crime rate. The change in spending showed little relationship with the following year’s change in the crime rate.](figures/04-spending-and-violence.png)

**Figure 5. Real police spending per resident and the violent-crime rate in Edmonton tended to move in opposite directions in the same year, but the link weakened when we excluded 2022 spending.** The chart pairs annual changes in inflation-adjusted spending per resident with changes in violent incidents per 100,000 residents from 2010 to 2025. The left panel uses crime in the same year and the right uses crime in the following year. The diamonds show that spending per resident fell after inflation in 2022, while the violent-crime rate rose in both 2022 and 2023. The dashed lines omit the point for 2022 spending. The axes approximate percentage changes. The correlation (r) measures how closely the changes follow a straight line. The shaded bands show uncertainty around the estimated average relationship. [Plotted pairs](output/tables/fig3_pairs.csv) · [Annual estimates](output/tables/associations.csv) · [EPS records](review/spending.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

**Excluding 2022 weakened the same-year correlation from −0.71 to −0.34.** The full series includes 15 annual comparisons. In 2022, spending per resident fell 8.9% after inflation while the violent-crime rate rose 14.4%. [Sensitivity checks](output/tables/additional_checks.csv)

The correlation was **−0.05** across the 14 pairs that matched annual changes in real spending per resident with changes in the violent-crime rate one year later. Reversing the timing also showed little association between changes in crime and the following year’s change in spending. [Calculation and uncertainty](docs/reproduction.md#crime-and-spending-correlations)

### Slower violent crime growth

**After Edmonton’s violent-crime rate rose, its growth slowed the following year in all three cases when real spending per resident rose and all three when it fell.** In each group, the crime rate fell twice and continued to rise more slowly once.

![In Edmonton, growth in the violent-crime rate slowed the following year in all three cases when spending per resident rose and all three when it fell. In each group the rate fell twice and rose more slowly once.](figures/05-slowdowns.png)

**Figure 6. Edmonton’s violent-crime rate fell or rose more slowly the next year in all six comparisons.** The chart covers 2010 to 2025. The circles show annual increases in violent incidents per 100,000 residents. The triangles show the following year’s percentage change. A triangle to the left of 0% means the rate fell. The groups show whether inflation-adjusted police spending per resident rose or fell in the first year. For example, the rate rose 7.2% in 2017 and another 1.2% in 2018. [All six cases](output/tables/readme_3_slowdowns.csv) · [EPS accounts](review/spending.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

### Edmonton and Calgary

**From 2019 to 2025, real police spending per resident fell 6.3% in Edmonton and 9.6% in Calgary while the violent-crime rate rose 7.2% in Edmonton and fell 2.7% in Calgary.** The nonviolent-crime rate fell in both cities.

![From 2019 to 2025, inflation-adjusted police spending per resident fell 6.3% in Edmonton and 9.6% in Calgary. The violent-crime rate rose in Edmonton and fell in Calgary.](figures/06-city-comparison.png)

**Figure 7. Edmonton’s violent-crime rate rose while Calgary’s fell.** Each bar compares 2025 with 2019 for the same jurisdiction. The cities’ crime rates count reported incidents per 100,000 residents. After adjusting for local inflation, police spending per resident fell 6.3% in Edmonton and 9.6% in Calgary. The lower panel shows inflation-adjusted police spending per Albertan. The combined total, contract policing and oversight expenses, and municipal grants overlap, so adding them would count some spending twice. [Chart data](output/tables/readme_4_geographies.csv) · [City accounts](review/comparison.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

Between 2010 and 2019, Calgary’s violent-crime rate grew faster than Edmonton’s. For spending, we compared the two cities in 2019 and 2025 directly, without estimating Calgary’s missing value for 2022. [Comparison evidence](review/comparison.md)

From 2019 to 2025, Alberta’s violent-crime rate rose 5.3% while combined provincial and local police spending per resident fell 13.8% after inflation. Spending per resident on the province’s narrower contract policing and oversight program rose 9.3% after inflation. [Provincial accounts](data/clean/province_annual.csv) · [Contract program](data/clean/province_contract_actual.csv) · [Accounting definitions](docs/sources.md)

Adding municipal grants to combined government spending would count the same money twice. We compare three measures of Alberta spending with the same provincial crime rate. [Provincial accounting scope](docs/sources.md)

### Alternative comparison periods

In Edmonton, real police spending per resident fell 5.7% from 2018 to 2025 but rose 3.9% from 2010 to 2025. Average annual spending per resident after inflation was 8.1% lower in 2023–2025 than in 2017–2019. The average violent-crime rate was 9.3% higher. Changes to reporting rules and service boundaries complicate comparisons with earlier years. [Alternative periods and annual changes](output/tables/baseline_windows.csv) · [Comparison review](review/comparisons.md) · [Verified figures](headlines.txt) · [Calculation records](claims.json)

## Reproducibility

[Printable report](output/edmonton-police-spending.pdf) · [Clean data](data/clean/) · [Executed Jupyter notebooks](notebooks/) · [Research protocol](docs/study-protocol.md)

The [full results](output/tables/) include [checks for influential years and fiscal-year alignment](output/tables/additional_checks.csv), the [complete model estimates](output/tables/associations.csv), and the [geographic comparison and pair counts](output/tables/readme_4_geographies.csv).

- Readers can check the [annual analysis data](data/clean/matched_annual_panel.csv), [clean datasets](data/clean/) and [source register](docs/sources.md).
- The analysis runs in [Notebook 1, source cleaning and validation](notebooks/01-source-cleaning.ipynb), [Notebook 2, trends and offence composition](notebooks/02-levels-and-offences.ipynb) and [Notebook 3, correlations and slowdowns](notebooks/03-associations-and-slowdowns.ipynb).
- Reproducing the results requires the [reproduction instructions](docs/reproduction.md), [complete results tables](output/tables/), [model code](scripts/analyse.py) and [protocol with dated amendments](docs/study-protocol.md).
- Readers can consult the [publication and verification plan](docs/publication-plan.md), [independent numerical audit](review/independent-audit.md) and [Calgary replication](review/comparison.md).

## Disclosures

The report has not undergone external peer review. Research teams used artificial intelligence to prepare the data and review the evidence. Separate code checked the main calculations against the source records.
