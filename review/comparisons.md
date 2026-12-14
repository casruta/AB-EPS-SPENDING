# Review of the Edmonton comparisons

The question is how actual EPS operating spending, staffing and recorded crime changed between 2019 and 2025. The last full pre-pandemic year remains the main comparison. This release uses the existing [source vintage](../docs/sources.md). The revisions change the presentation and checks. No original observations changed.

## Objections and decisions

| Objection | Independent check and decision |
| --- | --- |
| Did spending per resident rise 35%? | Total actual spending rose from $450.9 million to $608.7 million. Divide each year's spending by its own service population. The increase per resident was 11.6% before inflation. Converting 2019 spending with the Edmonton CPI ratio 170.5 / 143.2 first gives a 6.3% decline per resident. Figure 1 shows both. |
| Did EPS lose officers? | Sworn full-time equivalents rose 9.4%. Staffing per 100,000 fell 9.6% using the current-year UCR service population. The annual staffing survey uses a different population vintage. See [staffing definitions](prices-and-personnel.md). |
| Are the tallest bars the fastest growing offences? | Figure 3 ranks contributions to the overall rate. The 23 categories reconcile in counts. The sum of their rate differences is 92.86 versus the reported 92.88, within the rounding bound of 0.24 across both years. The two assault categories contributed (51.17 + 34.33) / 92.88, or 92% of the net rise. |
| Is extortion underrepresented? | Reports doubled while the rate increased from 13.78 to 22.77 per 100,000. The difference of 8.99 is smaller than either assault contribution. The 65.2% growth is faster than both. The chart gives both comparisons and defines the assault levels. |
| Can one event change the impression? | We flag fewer than 20 starting incidents because one event then changes count growth by more than five percentage points. For level 3 sexual assault, seven reports fell to three. A fourth would change count growth from −57.1% to −42.9%. This screen describes sensitivity and has no significance threshold. See [all counts and rates](../output/tables/fig2_violence_mix.csv). |
| Did the chosen year determine the result? | The 2018 and 2019 comparisons and both multi-year alternatives agree on direction for all three measures. The longer 2010 comparison reverses the spending result. The early years span a 2018 recording change and 2019 annexation. Compare [annual means and changes](../output/tables/baseline_windows.csv) and [influential years](../output/tables/omitted_years.csv). |
| Did spending cause the change? | The records measure reported incidents. They cannot isolate policing effects from changing exposure, reporting, service boundaries or other factors. The timing analysis remains descriptive. |

## Review coverage

This is a self-review using separate calculations. Python's CSV reader reconstructs the comparisons from clean records independently of the pandas plotting pipeline. It uses the same units and sources, checks the plotted values and tests each of the 57 endpoint records. The existing finance, timing and source audits cover other questions. The [headlines](../headlines.txt) are controlled comparison lines. The [register](../claims.json) preserves input keys and values. Review prose, diagrams and any separately drafted post in context. File hashes detect changes since review, including a changed title. They cannot assess new wording.

The full-size chart and underlying CSV preserve exact values. On a narrow screen use the full-size image for individual rows. Annual windows are arithmetic means of the annual rates or real per-resident amounts, with each year weighted equally. The chosen evidence and independent checks use the existing Python workflow. No new data acquisition package or change in scope was needed.
