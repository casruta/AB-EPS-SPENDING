# What the data show

This page looks at the clean data before any statistical analysis: how far each measure goes back, how much it moves and where to be careful. The [report](../../README.md) answers the research question.

![Four line charts compare Edmonton and Calgary from 2010 to 2025. Police spending rises in both cities before inflation. After inflation, spending per resident is lower in 2025 than in 2019 in both. Edmonton has the higher violent and nonviolent crime rates in every year.](overview.png)

Edmonton is the solid line and Calgary the dashed line. Calgary has no comparable spending figure for 2022, so its spending lines have a gap. The scales do not start at zero. [Data](../clean/spending_and_crime_panel.csv)

## Main patterns

- **Spending per resident peaked in 2021 in Edmonton and 2017 in Calgary**, after inflation. By 2025 it was $492 in Edmonton and $416 in Calgary, in 2025 dollars.
- **Edmonton’s violent-crime rate was highest in 2023**, and its nonviolent-crime rate was highest in 2004.
- **Edmonton spent more than its approved police budget in 5 of the 16 years from 2010 to 2025**: 2017, 2021, 2023, 2024, 2025. The largest gap in either direction was 1.7% of the budget.
- **Shoplifting reports in Edmonton rose from 8,248 in 2021 to 17,427 in 2025.** Online reporting may explain part of the increase.

## Lowest and highest crime rates, 1998–2025

Police-reported incidents per 100,000 residents, with the year in brackets.

| Place and type of crime | Lowest | Highest | 2025 | Change from 2024 |
| --- | ---: | ---: | ---: | ---: |
| Edmonton, violent | 1,077 (2004) | 1,456 (2023) | 1,385 | −2.5% |
| Edmonton, nonviolent | 5,694 (2012) | 10,574 (2004) | 6,447 | +4.8% |
| Calgary, violent | 670 (2013) | 1,098 (2000) | 1,047 | −0.2% |
| Calgary, nonviolent | 3,391 (2014) | 7,034 (1998) | 4,033 | +7.4% |
| Alberta, violent | 1,266 (2014) | 1,618 (2023) | 1,541 | −0.9% |
| Alberta, nonviolent | 5,840 (2013) | 8,472 (2004) | 5,849 | −0.6% |

## Largest one-year changes

A jump far above the usual yearly change is worth checking against the source before drawing a conclusion. The last column is the middle value of all yearly changes, ignoring direction.

| Measure | Year | Change from the year before | Usual yearly change |
| --- | ---: | ---: | ---: |
| Edmonton police spending | 2010 | +12.4% | 5.1% |
| Calgary police spending | 2025 | +9.8% | 3.8% |
| Combined provincial and local spending in Alberta | 2019 | +23.9% | 4.3% |
| Edmonton violent-crime rate | 2007 | +21.3% | 3.4% |
| Calgary violent-crime rate | 2018 | +14.2% | 5.7% |
| Edmonton nonviolent-crime rate | 2020 | −20.3% | 5.7% |
| Calgary nonviolent-crime rate | 2015 | +30.6% | 6.3% |

- **Alberta, 2019.** Combined police spending rose from $1.27 billion to $1.57 billion. Statistics Canada’s notes do not explain the jump, so do not read it as a policy change. [Details](../metadata/province_dictionary.md)
- **Edmonton police spending, 2010.** The source changes in 2010, from the City Auditor to a review for the Police Commission. The Auditor’s own 2010 figure is $284.7 million, close to the $283.4 million used here, so the change of source does not explain the increase.
- **Edmonton, 2007.** Reports of uttering threats rose from 718 to 1,023 in the same year that the violent-crime rate jumped. The source does not say why.

## Where to be careful

- **Violent crime in 1998.** Edmonton recorded only 61 reports of uttering threats in 1998, then 595 in 1999. That suggests incomplete recording in the first year. The report starts in 2010, so it is not affected.
- **Child sexual abuse material.** Edmonton’s count went from 56 in 2022 to 1,088 in 2023 and 1,497 in 2024, then back to 367 in 2025. Referrals from the northern Alberta Internet Child Exploitation unit increased in 2023 and 2024. There are no rows before 2011.
- **City returns are not police service accounts.** Police expense in the cities’ returns to the province was 1.6% to 4.6% higher than Edmonton’s police service spending and 1.1% to 4.7% higher than Calgary’s. Do not switch between the two within one series.
- **Two population figures for 2025.** The staffing survey uses 1,190,458 Edmonton residents, 3.9% fewer than the 1,238,295 behind the crime rates. Officers per resident look higher with the survey’s figure.
- **Publications disagree slightly.** The largest difference between two reports of Edmonton’s spending was $1.88 million, or 0.4%, in 2020. [All comparisons](../clean/edmonton_police_spending_source_check.csv)
- **Missing years.** Calgary police spending is missing for 2022. Staffing is missing for 2020 and 2024 because the survey did not run. A blank number means unknown, never zero.
