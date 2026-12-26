# How does police spending relate to violent crime in Edmonton?

## Abstract

**From 2010 to 2025, annual changes in Edmonton’s police spending per resident showed little correlation with changes in the violent-crime rate the following year.** I adjusted spending for inflation and counted incidents that police recorded.

I examined the Edmonton Police Service’s approved operating budget and its actual spending separately. I checked whether the violent-crime rate fell in the year of each budget increase and again the next year. I also compared spending and crime rates in Edmonton, Calgary and Alberta as a whole.

## Key findings

- From 2019 to 2025, Edmonton’s police spending per resident fell 6.3% after inflation.
- Over the same period, the violent-crime rate rose 7.2% and the nonviolent-crime rate fell 27.9%.
- From 2011 to 2024, Edmonton’s police budget rose 13 times in current dollars. For 4 of those 13 increases, the violent-crime rate fell in the budget year and again the next year.

## Introduction

A slower rise in the violent-crime rate still means more reported incidents per resident. If the rate rises 7% one year and 1% the next, it has risen twice. I counted a decline only when police recorded fewer violent incidents per 100,000 residents than the year before.

Edmonton City Council approves the city’s contribution to policing. I compared the full operating budget of the Edmonton Police Service (EPS) with what EPS spent each year from 2010 to 2025. Both figures cover all funding sources, including provincial grants.

## Data sources

I used records available by **10 December 2026**. Community Safety Knowledge Alliance and MNP compiled police budgets and expenses for the Edmonton Police Commission and Peel Regional Police Board. I used their review and later EPS annual reports for Edmonton. I also used records from the City of Edmonton, Calgary Police Service, the Government of Alberta and Statistics Canada. I excluded partial crime figures for 2026 and projected budgets.

I matched the police service records to Statistics Canada’s annual crime rates by service and year. For each comparison I used the population of the area the service covered that year. In 2019, EPS took over policing from the Royal Canadian Mounted Police in areas Edmonton annexed from Leduc County and Beaumont. [Reporting and boundary records](review/context.md) · [Data guide and downloads](data/README.md)

[Printable report](output/edmonton-police-spending.pdf)

## Statistical methods

The **budget** is the amount approved for EPS operations. **Spending** is what EPS actually spent on those operations. Both exclude the capital budget. To calculate **real spending per resident**, I use Statistics Canada’s Consumer Price Index for Edmonton to express each year’s spending in 2025 Canadian dollars. I then divide by the population EPS served that year.

A **crime rate** is the number of incidents police recorded per 100,000 residents. If the population grows faster than the number of incidents, the rate falls even though police record more incidents. I use 2019 as a starting point because it was the last full year before the pandemic. [Definitions and coverage](data/metadata/crime/data_dictionary.md) · [Financial records](review/spending.md)

**The 2019 benchmarks** show how much spending and staffing EPS would have needed in 2025 to maintain its 2019 levels per resident. I multiplied the population EPS served in 2025 by its 2019 spending per resident in 2025 dollars and subtracted actual 2025 spending. I repeated the calculation for sworn officers, measuring staffing in full-time equivalents.

**Percentage changes** use the earlier value as the denominator. I subtract that value from the later one, divide by the earlier value and multiply by 100. For year-over-year changes I use the preceding year. For a comparison with 2019 I keep the denominator fixed at its 2019 value.

**Offence contributions** measure how much each category added to or subtracted from the overall change in the violent-crime rate. I subtract each category’s 2019 rate from its 2025 rate. To express its contribution as a share, I divide that difference by the net change in the total rate and multiply by 100.

**Budget comparisons** cover increases from 2011 through 2024. I counted increases in the total operating budget before adjusting for inflation, then repeated the comparison using the inflation-adjusted budget per resident. I compared the violent-crime rate with the previous year’s rate twice, once in the budget year and again the next year. I also compared the rates one year before and one year after each increase.

**Pearson correlations** measure how closely two series move together. For each series I took the natural logarithm of the ratio of each year’s value to the previous year’s value. Multiplying this change by 100 approximates the percentage change. I paired each annual change in real spending per resident with the change in the violent-crime rate in the same year, then repeated the calculation with the change in the violent-crime rate one year later. A negative correlation means larger spending increases tended to coincide with smaller increases or larger declines in the violent-crime rate. A value near zero indicates little linear association. These comparisons describe timing and do not establish causation.

**To check whether the rise in the violent-crime rate slowed**, I selected years when the rate rose and I had data for the following year. I grouped those years by whether inflation-adjusted spending per resident rose or fell. In each group, I counted how often the rate fell or rose more slowly the next year. [All eligible years](output/tables/growth_episodes.csv) · [Cases where crime rose before spending changed](output/tables/prior_rising_crime.csv)

## Results

### Spending per resident

**After inflation, Edmonton spent about $33 less on policing per resident in 2025 than in 2019.** Total spending rose 35.0% before inflation and 13.4% after inflation. The population EPS served grew 21.0%, outpacing the increase in spending after inflation. Spending per resident rose 11.6% before inflation but fell 6.3% after inflation, from $525 to $492 in 2025 dollars. [Spending, population and crime in 2019 and 2025](output/tables/readme_1_endpoints.csv)

![From 2019 to 2025, Edmonton’s population grew faster than inflation-adjusted police spending and the number of sworn officers. Spending per resident fell 6.3% after inflation, and officers per 100,000 residents fell 9.6%.](figures/00-spending.png)

**Figure 1. Edmonton’s population grew faster than police staffing and inflation-adjusted spending.** The bars compare 2025 with 2019. The Edmonton Police Service increased sworn staffing from 1,885 to 2,062 full-time equivalents. Over the same period, the number of officers per 100,000 residents fell from 184.2 to 166.5, a drop of 9.6%. [Chart data](output/tables/fig0_spending.csv) · [EPS accounts](review/spending.md) · [Consumer prices](https://doi.org/10.25318/1810000501-eng) · [Officer counts](https://doi.org/10.25318/3510007701-eng)

In 2025, EPS would have needed another **$40.93 million** to match the purchasing power of its 2019 spending per resident. Matching the number of sworn officers per resident would have required the equivalent of about **219 additional full-time officers**. These comparisons do not establish how many officers Edmonton needs. [Calculations](output/tables/eps_benchmarks.csv) · [Population and staffing definitions](review/prices-and-personnel.md)

**Personnel costs accounted for 96.9% of the increase in EPS operating expenses from 2024 to 2025.** [EPS financial summary](https://2025.epsannualreport.ca/) · [Expense detail](data/clean/edmonton_police_budget_and_funding.csv)

### Crime rates, 2019–2025

**Edmonton’s violent-crime rate rose 7.2% from 2019 to 2025, while its nonviolent-crime rate fell 27.9%.** EPS recorded 29.7% more violent incidents. The rate grew more slowly than the number of incidents because the population also grew.

![The chart compares each year from 2010 to 2025 with 2019. In 2025, compared with 2019, the violent-crime rate was 7.2% higher, the nonviolent-crime rate was 27.9% lower and inflation-adjusted police spending per resident was 6.3% lower.](figures/01-edmonton-trends.png)

**Figure 2. In 2025, Edmonton’s violent-crime rate exceeded its 2019 level while the nonviolent-crime rate and real spending per resident were lower.** The lines track inflation-adjusted police spending per resident and the rates of violent and nonviolent crime per 100,000 residents. For each year from 2010 to 2025, the chart shows the percentage difference from each figure’s 2019 value. At 0%, the value matched its 2019 level. The shading marks the first two years of the pandemic. Edmonton’s violent-crime rate fell from 2024 to 2025 but remained 7.2% above its 2019 level. [Chart data](output/tables/fig1_trends.csv) · [EPS accounts](review/spending.md) · [Crime records](https://doi.org/10.25318/3510018301-eng) · [Prices](https://doi.org/10.25318/1810000501-eng)

The decline in the property-crime rate accounted for about two-thirds of the drop in the nonviolent-crime rate from 2019 to 2025. In the final year, from 2024 to 2025, the nonviolent-crime rate rose. I included property crime and other nonviolent Criminal Code offences. I excluded traffic offences, drug offences and offences under other federal laws. [Annual rates](data/clean/crime_by_year.csv)

From 2024 to 2025, Edmonton’s violent-crime rate fell, but its Violent Crime Severity Index rose 3.2%. The index gives more weight to serious offences, so the index can rise even when the number of incidents per resident falls. [Severity series](https://doi.org/10.25318/3510019001-eng) · [EPS year-end comparison](https://www.edmontonpolice.ca/News/MediaReleases/2025crimedataJul29)

### Offences driving the increase

**Level 1 and level 2 assaults accounted for 92% of the net rise in Edmonton’s violent-crime rate from 2019 to 2025.** Together, the two assault rates rose by 85.50 incidents per 100,000 residents. The overall rate rose by 92.88 incidents per 100,000 after declines in robbery and other offences offset some of the increases.

[Statistics Canada](https://www23.statcan.gc.ca/imdb/p3VD.pl?CLV=1&CPV=1.1&CST=01012015&CVD=257742&D=1&Function=getVD&MLV=3&TVD=257740) groups police reports of assault by level across Canada. The Criminal Code describes the offences without numbering them by level.

- **Level 1** means common assault ([section 266](https://laws-lois.justice.gc.ca/eng/acts/C-46/section-266.html)). An example is deliberately shoving someone without their consent and causing no injury.
- **Level 2** covers assault involving bodily harm, choking, suffocation or strangulation. It also includes carrying, using or threatening to use a weapon or imitation weapon during an assault ([section 267](https://laws-lois.justice.gc.ca/eng/acts/C-46/section-267.html)).

Common assault contributed more to the rise in the violent-crime rate than extortion, even though extortion reports doubled from 141 to 282. EPS recorded far more common assaults than extortions in 2019. From 2019 to 2025, EPS recorded 36.3% more level 1 assaults and 37.9% more level 2 assaults. The corresponding rates rose 12.7% and 14.0%. The common assault rate rose by 51.17 incidents per 100,000 residents, nearly six times the increase in the extortion rate.

![Among 23 categories of violent crime in Edmonton, common assault added the most incidents per 100,000 residents between 2019 and 2025. Robbery showed the largest decline in incidents per 100,000.](figures/02-violence-mix.png)

**Figure 3. Common assault added the most incidents per 100,000 Edmonton residents from 2019 to 2025.** The bars show the change in reported incidents per 100,000 residents from 2019 to 2025. The last column shows the percentage change from each offence’s 2019 rate. For example, the extortion rate rose from 13.78 to 22.77 per 100,000 residents. That increase of 8.99 represents 65.2% growth. “Other violent offences” is short for Statistics Canada’s “Total other violent violations” (code 180). [Chart data](output/tables/fig2_violence_mix.csv) · [Selected offences, including homicide](data/clean/crime_selected_offences.csv) · [Offence definitions and rates](https://doi.org/10.25318/3510018301-eng)

### Crime after budget increases

The approved EPS operating budget rose in current dollars in 13 of the 14 years from 2011 to 2024. It fell 0.04% in 2022. The violent-crime rate fell in 8 of the 13 budget years and in 8 of the following years. Only 4 increases coincided with declines in both years.

**In 7 of 13 cases, the violent-crime rate was lower the year after a budget increase than the year before it.** A decline in one year can outweigh a rise in the other. The rate fell in both years only for the budget increases in 2013, 2019, 2020 and 2024.

![The chart compares annual percentage changes in Edmonton’s police budget before and after inflation with changes in the violent-crime rate from 2011 to 2025. The budget rose in 2024 and 2025 while the violent-crime rate fell.](figures/03-crime-after-budget-increases.png)

**Figure 4. Edmonton’s police budget rose in 2024 and 2025 while its violent-crime rate fell.** Each row from 2011 to 2025 compares the approved operating budget and reported violent incidents per 100,000 residents with the previous year. In 2024, the budget grew 11.52% before inflation and 8.52% after inflation. The violent-crime rate fell 2.37% that year. [Annual data](output/tables/budget_and_crime_by_year.csv) · [Budgets](review/spending.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

Edmonton’s violent-crime rate fell another 2.51% in 2025, bringing it 4.82% below its 2023 level. The records end in 2025, so 2024 is the last budget year with a full year of follow-up.

After adjusting for inflation, I counted 9 increases in the budget per resident. The violent-crime rate fell in the budget year and again the next year for 4 of those 9 increases. I counted declines after increases in the [approved budget](output/tables/readme_2_budget_declines.csv) and in [actual spending](output/tables/increase_outcomes.csv) separately.

### Spending and next-year crime

**I found little connection between annual changes in inflation-adjusted police spending per resident and the following year’s change in Edmonton’s violent-crime rate.**

![In Edmonton, faster growth in inflation-adjusted police spending per resident tended to coincide with slower growth in the violent-crime rate. The change in spending showed little relationship with the following year’s change in the crime rate.](figures/04-spending-and-violence.png)

**Figure 5. Real police spending per resident and the violent-crime rate in Edmonton tended to move in opposite directions in the same year, but the link weakened when I excluded 2022 spending.** The chart pairs annual changes in inflation-adjusted spending per resident with changes in violent incidents per 100,000 residents from 2010 to 2025. The left panel uses crime in the same year and the right uses crime in the following year. The diamonds show that spending per resident fell after inflation in 2022, while the violent-crime rate rose in both 2022 and 2023. The dashed lines omit the point for 2022 spending. The axes approximate percentage changes. The correlation (r) measures how closely the changes follow a straight line. The shaded bands show uncertainty around the estimated average relationship. [Plotted pairs](output/tables/fig3_pairs.csv) · [Annual estimates](output/tables/associations.csv) · [EPS records](review/spending.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

**Excluding 2022 weakened the same-year correlation from −0.71 to −0.34.** The full series includes 15 annual comparisons. In 2022, spending per resident fell 8.9% after inflation while the violent-crime rate rose 14.4%. [Sensitivity checks](output/tables/additional_checks.csv)

The correlation was **−0.05** when I compared each year’s change in real spending per resident with the following year’s change in the violent-crime rate. I could make 14 such comparisons. I also found little correlation when I compared the change in the violent-crime rate with the following year’s change in spending. [Calculation and uncertainty](docs/reproduction.md#crime-and-spending-correlations)

### Slower violent crime growth

**Edmonton’s violent-crime rate rose in six years from 2011 to 2024. Each time, the rate fell or rose more slowly the following year.** Real spending per resident rose in three of those six years and fell in the other three. In each group, the violent-crime rate fell twice the following year and rose more slowly once.

![In Edmonton, growth in the violent-crime rate slowed the following year in all three cases when spending per resident rose and all three when it fell. In each group the rate fell twice and rose more slowly once.](figures/05-slowdowns.png)

**Figure 6. Edmonton’s violent-crime rate fell or rose more slowly the next year in all six comparisons.** The chart covers 2010 to 2025. The circles show annual increases in violent incidents per 100,000 residents. The triangles show the following year’s percentage change. A triangle to the left of 0% means the rate fell. The groups show whether inflation-adjusted police spending per resident rose or fell in the first year. For example, the rate rose 7.2% in 2017 and another 1.2% in 2018. [All six cases](output/tables/readme_3_slowdowns.csv) · [EPS accounts](review/spending.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

### Edmonton and Calgary

**From 2019 to 2025, real police spending per resident fell 6.3% in Edmonton and 9.6% in Calgary while the violent-crime rate rose 7.2% in Edmonton and fell 2.7% in Calgary.** The nonviolent-crime rate fell in both cities.

![From 2019 to 2025, inflation-adjusted police spending per resident fell 6.3% in Edmonton and 9.6% in Calgary. The violent-crime rate rose in Edmonton and fell in Calgary.](figures/06-city-comparison.png)

**Figure 7. Edmonton’s violent-crime rate rose while Calgary’s fell.** Each bar compares 2025 with 2019 for the same jurisdiction. The cities’ crime rates count reported incidents per 100,000 residents. After adjusting for local inflation, police spending per resident fell 6.3% in Edmonton and 9.6% in Calgary. The lower panel shows inflation-adjusted police spending per Albertan. The combined total, contract policing and oversight expenses, and provincial grants to municipalities overlap, so adding them would count some spending twice. [Chart data](output/tables/readme_4_geographies.csv) · [City accounts](review/comparison.md) · [Crime rates](https://doi.org/10.25318/3510018301-eng)

Between 2010 and 2019, Calgary’s violent-crime rate grew faster than Edmonton’s. For spending, I compared the two cities in 2019 and 2025 directly, without estimating Calgary’s missing value for 2022. [Comparison evidence](review/comparison.md)

From 2019 to 2025, Alberta’s violent-crime rate rose 5.3% while combined provincial and local police spending per resident fell 13.8% after inflation. Spending per resident on the province’s narrower contract policing and oversight program rose 9.3% after inflation. [Provincial accounts](data/clean/alberta_police_spending_and_grants.csv) · [Contract program](data/clean/alberta_contract_policing_spending.csv) · [Accounting definitions](docs/sources.md)

Alberta’s municipal policing grants help pay for services that municipalities already count in their expenses. Adding the grants to combined provincial and local spending would count the same money twice. I compared the change in the provincial violent-crime rate separately with the change in each of the three spending measures. [Provincial accounting scope](docs/sources.md)

### Alternative comparison periods

In Edmonton, real police spending per resident fell 5.7% from 2018 to 2025 but rose 3.9% from 2010 to 2025. Average annual spending per resident after inflation was 8.1% lower in 2023–2025 than in 2017–2019. The average violent-crime rate was 9.3% higher. Changes to reporting rules and service boundaries complicate comparisons with earlier years. [Alternative periods and annual changes](output/tables/baseline_windows.csv) · [Comparison review](review/comparisons.md) · [Verified figures](headlines.txt) · [Calculation records](claims.json)

## Disclosures

The report has not undergone external peer review. I used artificial intelligence to prepare the data and review the evidence. I checked the main calculations against the source records using separate code.
