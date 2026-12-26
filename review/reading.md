# Can readers interpret the Edmonton report?

On 14 December 2026, separate agents drafted the narrative, checked the published numbers and read the seven charts. The first reader received only the screen images and proposed captions. A second reader interpreted the revised charts before reading the full report. These were simulated readings by agents. They do not establish how the public will respond.

## First readings and source checks

| Figure | What the reader understood | What the analyst checked |
| --- | --- | --- |
| 1 | Total spending rose 13.4% after inflation while spending per resident fell 6.3%. | The [spending rows](../output/tables/fig0_spending.csv) show population growth of 21.0%. The 35.0% figure covers total spending before inflation. |
| 2 | In 2025 the violent-crime rate was 7.2% above 2019 even though it fell from 2024. | The [annual comparisons](../output/tables/fig1_trends.csv) show 9.95% above the baseline in 2024 and 7.19% above it in 2025. All three changes equal zero in 2019. |
| 3 | Common assault rose by 51.17 incidents per 100,000 residents, or 12.7%. | The [offence rows](../output/tables/fig2_violence_mix.csv) give 404.38 and 455.55 for code 1430. Extortion rose by 8.99 per 100,000, or 65.2%. |
| 4 | In 2022 the budget fell 0.04% before inflation while the violent-crime rate rose 14.37%. | Each [budget row](../output/tables/budget_and_crime_by_year.csv) compares with the previous year. The 2024 budget grew 11.52% before inflation and 8.52% after inflation. |
| 5 | Spending per resident fell after inflation in 2022 while the violent-crime rate rose in 2022 and 2023. | In the [2022 row](../output/tables/fig3_pairs.csv) the spending change is negative and both crime changes are positive. There are 15 same-year pairs and 14 following-year pairs. |
| 6 | The violent-crime rate rose 7.2% in 2017 and another 1.2% in 2018. | The [six pairs](../output/tables/readme_3_slowdowns.csv) use annual percentage changes. In each spending group two rates fell and one rose more slowly. |
| 7 | The violent-crime rate rose 7.2% in Edmonton and fell 2.7% in Calgary. | Each [city comparison](../output/tables/readme_4_geographies.csv) uses its own 2019 value. These changes alone cannot tell us which city had the higher rate. |

## Revisions and second reading

The first reader identified unexplained shading in Figure 2, the scope of the other offences row, what the dashed lines excluded in Figure 5 and which Alberta amounts accounted for inflation. The revisions identify the pandemic years, Statistics Canada category 180, the omitted 2022 spending observation and the inflation adjustment in the lower panel. The second reader understood the fixed comparison year and the timing of the spending observations. We then clarified that category 180 is a named category, explained the correlation symbol and specified that the provincial amounts cover policing.

A fresh reading of Figures 3, 5 and 7 confirmed the distinction between counts and rates, the two time periods and the overlapping provincial measures. We aligned the provincial program name with the chart and supplied the full source label for code 180.

After reading the full report, the second reader distinguished the four cases with two annual declines from the seven cases with a net decline. The reader explained that only one small budget cut, overlapping years and changes in reporting make causal conclusions unreliable.

We checked the web layout at 375 and 1,280 pixels and reviewed the 11-page print layout. Each chart stays with its caption. Figure 3 contains 23 categories, so readers may need to enlarge the image or open its linked table on a phone. The English readability estimate is approximately Grade 9. The original draft also scored near Grade 9 despite the unclear comparison in Figure 2.

## First-sentence review of the revised report

An independent reviewer who had seen the earlier report received only the [numbered openings](openings.txt) of the revision. This was a new editorial reading with prior knowledge of the evidence. The first response was:

> From 2019 to 2025, inflation-adjusted police spending per resident fell 6.3% in Edmonton and 13.8% across Alberta, while recorded violent-crime rates rose 7.2% and 5.3%, respectively. In Calgary both measures fell. Edmonton’s annual changes in real spending per resident showed little relationship with the next year’s change in violent crime across 14 comparisons (r = −0.05). The short series, sensitivity to the starting year and differences between cities prevent a causal conclusion.

The reader flagged line 119 because the previous geographic comparison concerned Alberta. We specified Edmonton, checked the alternative starting years against [the spending series](../output/tables/baseline_windows.csv), added both cities’ spending changes at line 99 and converted the link lists at lines 139–142 to sentences. The [geographic comparisons](../output/tables/readme_4_geographies.csv) support the revised city figures, the three provincial measures remain separate, and the 14 Edmonton pairs yield a correlation of −0.0454 before rounding. The reviewer confirmed that the revised outline resolved the concerns and returned this reading:

> From 2019 to 2025, real police spending per resident fell 6.3% in Edmonton, 9.6% in Calgary and 13.8% across Alberta. Recorded violent-crime rates rose 7.2% in Edmonton and 5.3% across Alberta but fell 2.7% in Calgary. Edmonton’s changes in real spending per resident had little correlation with changes in the violent-crime rate the next year (−0.05 across 14 comparisons). The short series, sensitivity to the comparison years and different city trends prevent a causal conclusion.

## Data report review

The revised methods distinguish budget changes from inflation-adjusted spending per resident. In four of the 13 comparisons with a budget increase, the rate fell in both years. Annual changes in actual spending per resident and the next year’s violent-crime rate had little linear association (r = −0.05). The review checked the opening sentences, section order and explanation of the calculations against the reported results.

## Attribution and author voice

I revised the article to distinguish Edmonton City Council’s municipal funding decision from the Edmonton Police Service’s total operating budget and actual expenses. An independent AI reader reviewed the [numbered openings](openings.txt) before reading the report and gave this interpretation.

> Changes in Edmonton’s real police spending per resident showed almost no correlation with changes in the reported violent-crime rate a year later across 14 pairs, which cannot establish how policing affects crime or be read as a result about approved budgets.

I used the [finance record](spending.md) and checked the original [Police Budgeting Review](https://edmontonpolicecommission.com/wp-content/uploads/2024/08/Police-Budgeting-Final-Report_June-2022-002.pdf) against the SHA-256 digest in the [EPS manifest](../data/metadata/spending/eps_manifest.csv). Its title page and opening summary identify the study team and commissioning bodies. Pages 13–14 describe municipal funding, and pages 70–71 distinguish gross budgets from actual expenditures. EPS reports supply the later financial summaries. The [boundary records](context.md) identify the police services involved in the 2019 transfer and the [provincial definitions](../data/metadata/province_dictionary.md) identify the government paying municipal grants. An independent AI verifier checked the attributions.

The English Markdown grew from 2,735 to 2,795 whitespace-separated words. I checked numbers and link destinations against both previous language editions and used the existing caption checker to compare the seven examples with their CSVs and offline HTML. Figure 5 now uses the author’s singular voice. Figure 7 specifies that Alberta pays the grants to municipalities. The comparison, data and plots are unchanged. I inspected all 11 print pages. The renderer loaded its self-contained print HTML directly into Chromium because this environment blocks local file URLs. All seven charts remain with their captions and the PDF retains 41 distinct clickable URLs.

## Review of terminology and meaning in both languages

An independent AI reader read the openings first and then checked the complete English and French drafts. The reader understood the comparison as follows.

> From 2019 to 2025, Edmonton’s police spending per resident fell 6.3% after inflation and its violent-crime rate rose 7.2%. Over the longer period, annual spending changes showed little correlation with the next year’s rate changes. The comparison cannot establish cause.

A separate AI verifier checked the wording against the retained records. The annual panel and budget tables show two consecutive rate declines after 4 of 13 increases in the total approved budget in current dollars, counting the budget year as the first year. The corresponding count for the inflation-adjusted budget per resident is 4 of 9. Actual spending enters a separate comparison.

## Link check after the data files were renamed

On 25 December 2026 the clean data files received descriptive names. The README, web page and PDF changed only in the addresses of four data links and one new link to the [data guide](../data/README.md). The wording, figures and values are unchanged, so the reading answers above still apply. A comparison of 55 CSV files found no changed value.
