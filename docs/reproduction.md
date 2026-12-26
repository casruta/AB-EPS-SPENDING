# Reproducing the report

Run commands from the project root. The reference environment used Python 3.12.16. Install [the pinned analysis dependencies](../requirements.txt) in a virtual environment. All analysis CSVs, executed notebooks and figures are versioned. No API key is required.

## Repository layout

| Path | Purpose |
| --- | --- |
| `scripts/source/` | Download Statistics Canada and Calgary inputs and prepare selected municipal financial extracts. |
| `scripts/` | Run source verification, cleaning, analysis, report generation and release checks. |
| `data/raw/`, `data/metadata/`, `data/clean/` | Browse retained source records, provenance and validation metadata, and analysis-ready inputs. Start with the [data guide](../data/README.md). |
| `data/exploration/` | Read ranges, large changes, gaps and cautions in the clean data. |
| `notebooks/`, `review/` | Follow the executable analysis walkthroughs and inspect the source and methods reviews. |
| `figures/`, `output/` | Find the published charts, tables and PDF. |

## Re-run the analysis from the clean data

```sh
python -m pip install -r requirements.txt
python scripts/analyse.py
python scripts/trajectory_checks.py
python scripts/budget_and_crime.py --write
python scripts/report_tables.py
python scripts/figures.py
python scripts/analyze_peer.py
python scripts/verify_peer.py
python scripts/report_tables.py --check
```

The full matched annual data are in `data/clean/`. The models use available consecutive calendar changes from 2010–2025. Each city uses its own CPI and population. One row per exposure, outcome and timing is in `output/tables/associations.csv`. In the period table, a percentage is always relative to the first named year. In the episode table, percentage-point slowdowns are differences between ordinary year-over-year growth rates. Pearson tests use log changes. The two types of change are separately labelled.

The three notebooks can be opened directly in Jupyter. To regenerate their saved outputs, install a local Python kernel and run the generator. In environments that cannot open a local TCP socket, `--in-process` executes the same cells in an IPython kernel. Notebooks 2 and 3 use the included clean inputs. Notebook 1 rebuilds source tables and may need the download described below.

```sh
python -m ipykernel install --user --name police-study --display-name 'Police study'
python scripts/make_notebooks.py --kernel police-study
```

## Rebuild or audit the clean inputs

Selected financial cells, CPI and personnel rows, provincial grant records, source identifiers, raw source URLs, validation code and hashes are included. The repository omits three machine-readable source copies that can be recovered from Statistics Canada. The initial crime download is about 303 MB compressed. A rebuild from previously verified copies works offline. Reproducing the published models from the versioned clean data needs no download. A new publisher vintage changes the analysis and must be checked separately. Never substitute it for a hash-pinned release.

```sh
python scripts/ensure_source_files.py
python scripts/clean_crime.py
python scripts/clean_spending.py
python scripts/clean_context.py
python scripts/clean_peer.py
python scripts/clean_province_spending.py
python scripts/clean_province_contract.py
python scripts/test_crime.py
python scripts/analyse.py
python scripts/trajectory_checks.py
python scripts/budget_and_crime.py --write
python scripts/report_tables.py
python scripts/figures.py
python scripts/analyze_peer.py
python scripts/verify_peer.py
python scripts/explore_data.py
python scripts/check_data.py
python scripts/audit_headlines.py
python scripts/validate_deliverables.py
```

For independent acquisition of the municipal records see [finance](../review/spending.md), [CPI and personnel](../review/prices-and-personnel.md), [Calgary](../review/comparison.md), [UCR](../review/crime_methods.md) and [Alberta](../data/metadata/province_dictionary.md). Full EPS PDFs and municipal spreadsheets are not bundled. Refresh scripts and source-specific dependency notes are in those appendices. Government and research material retain their original terms.

## Interpretation and outputs

- In `associations.csv`, the year list refers to the **spending-change end year**. A following-year pair matches growth ending in year t to crime growth ending in t + 1. For levels, the same list contains the observed calendar years. The acceleration comparison uses the next minus current ordinary growth rates in percentage points.
- `slope_per1pct` in the change models is 100 × [(1.01)^slope − 1]. It compares the fitted crime-rate growth factors under a 1% difference in annual spending growth factor. HC3 and one-lag HAC are approximate model intervals, not causal bounds. Serial correlation, multiple related analyses and short series limit precision. Use the one-lag HAC check chiefly on Edmonton's fully consecutive main sample.
- `omitted_years.csv` omits one underlying calendar year and removes every affected difference. Columns labelled `loo_r` in model outputs omit a single usable pair. `additional_checks.csv` documents influential pairs, reverse ordering and fiscal-year alignment.
- The seven charts in `figures/` use the Velocity preset with Inter and JetBrains Mono from `docs/fonts`. Their counterparts in `figures/print/` use an opaque white page. Each chart's plotted values are available in the CSV linked in its caption under `output/tables/`. Four reader-facing results tables are linked from the report as `output/tables/readme_*.csv`.
- To regenerate the PDF and offline HTML, install Pandoc, Chromium and the packages in [requirements-render.txt](../requirements-render.txt). Run `python scripts/render_report.py --branch main --index index.html`. The PDF links to sources and to project files on the `main` branch.
- The [publication and verification plan](publication-plan.md) gives the PR sequence and coverage of the research questions. To check the published results, run `python scripts/verify_release.py`. For a full source rebuild and a new execution of all three notebooks, run `python scripts/verify_release.py --from-source --notebooks` from a fresh checkout.

## Crime and spending correlations

Annual growth in the [supplementary spending pairs](../output/tables/fig3_pairs.csv) is 100 times the difference in natural logarithms of consecutive annual values. These values approximate percentage growth. The [same-year and next-year estimates](../output/tables/associations.csv) are Pearson correlations.

The estimated **next-year** association for a 1% difference in the spending growth factor was a **0.07% lower** violent-rate growth factor. The approximate 95% interval for that regression slope ran from **0.95% lower to 0.83% higher**. We used HC3 standard errors, which allow the variability of the errors to differ across observations, with a small-sample *t* reference. An alternative interval allowing one year of serial dependence ran from 0.65% lower to 0.52% higher. With 14 pairs, neither interval supports a precise claim of negligible impact.

The same-year result is sensitive to timing. Dropping the 2022 spending-change pair weakens *r* from −0.71 to −0.34. Omitting 2020 and 2021 before forming differences gives −0.36 in the same year and +0.17 the next. The rank correlations on all eligible pairs are −0.57 and −0.06, respectively. The two-year-lag violent-crime correlation is +0.26 (13 pairs). Using Alberta CPI gives −0.69 in the same year and −0.06 the next. No year was dropped from the main estimates. [Sensitivity checks](../output/tables/sensitivity.csv) · [Year-by-year omissions](../output/tables/omitted_years.csv)

## Budget increases and subsequent crime declines

Run `python scripts/budget_and_crime.py --write` to rebuild the [annual comparison](../output/tables/budget_and_crime_by_year.csv). Figure 4 compares each year with the year before. It uses the total approved gross operating budget in current dollars (`budget_change_pct`) and after adjustment with Edmonton CPI (`real_budget_change_pct`). The separate real budget per resident series also divides the adjusted total by the EPS service population. The crime column shows the percentage change in the police-reported violent-crime rate per 100,000 residents.

The follow-up counts increases in the approved budget in current dollars. For an increase in year t, the rate change in the budget year compares t with t−1 (`violent_same_change_pct`), the year after compares t+1 with t (`violent_next_change_pct`), and the change from before the increase to one year after compares t+1 directly with t−1 (`violent_net_change_pct`). Both annual comparisons must be strict declines to count as two consecutive falls. The last year has blank follow-up fields. Results describe overlapping observations.


## Reading the seven figures

Figure numbers follow the questions. The file names of the original three charts are retained for existing links. Figure 2 uses the change from 2019 (the index minus 100). Figure 3 uses the 23 separately rounded offence rates, so their sum can differ slightly from the aggregate. For Figure 5, the solid fit uses all available pairs and the dashed fit omits the spending change ending in 2022. The shaded intervals use HC3 standard errors and a 95% pointwise t interval for the fitted mean. Neighbouring years may be dependent.

The [outcome counts](../output/tables/increase_outcomes.csv) count at least one decline when either annual comparison falls. A lower endpoint compares t+1 directly with t−1. An increase in actual real per-resident spending uses the same tests as a budget increase, with its own eligible years. These overlapping comparisons are descriptive additions to the original protocol.

The [benchmarks](../output/tables/eps_benchmarks.csv) apply the unrounded 2019 real expense and sworn officer ratios to the 2025 EPS population, then subtract actual 2025 levels. The staffing difference is rounded to the nearest officer. The personnel share divides the change in personnel costs by the change in gross operating expense, using both years from the 2025 EPS annual report. All calculations use the existing source vintage.

### Checking EPS finances independently

Run `python scripts/audit_finance.py`. For 2010–2025 it reads both gross cells from the selected annual source, applies each cell’s dollar multiplier and checks the approved budget and actual expenses separately. It multiplies each total by the ratio of 2025 Edmonton CPI to that year's CPI, then divides by the service population. Year-over-year change uses the previous year's value as the denominator.

The [reconciliation table](../data/clean/edmonton_police_spending_source_check.csv) preserves alternative figures. In 2024 the variance report lists $563.871 million in actual expenses. The two annual reports agree on $564.376 million, the study value. The $505,000 difference does not affect approved budgets.

### Testing the timing of changes

Run `python scripts/audit_timing.py` to reproduce violent-crime declines in the budget year, the next year, both, either, and over the full two years. Only 2011–2024 have both neighbours. Comparing 2011–2024 with the subset of years with nominal increases leaves just one year outside the subset. The full set gives context and shares observations with the subset. It cannot estimate the effect of a budget decision.

The independent calculation also checks 55 correlations in each city using annual log changes. It tests alternate price and population measures, reversed ordering, pandemic exclusions and year omissions. Removing a raw year invalidates both changes touching it. Removing a single spending change leaves adjacent changes available. Calgary’s missing 2022 expense stays missing.

## Review comparisons after a refresh

Run `python scripts/review_comparisons.py --candidate work/next-release` with a new directory after regenerating the tables. Compare changes.json with the previous register, including old values, source keys, direction and the order of categories. Diff baseline_windows.csv, the working data and the plotted tables against the previous release. Check both count and rate rankings, update the years in the adapter and plots together for a new period, and explain changed conclusions. Preserve the previous release in Git.

After review, copy the candidate claims.json and headlines.txt to the root and baseline_windows.csv to output/tables. Inspect every flagged observation, regenerate the README, notebook, images, HTML and PDF, and update [the review](../review/comparisons.md). Record flag decisions and reviewed SHA-256 values in [review.json](../review.json) using `sha256sum` on the listed files. Never approve a hash without inspecting its diff. Run `python scripts/verify_release.py` and the full source and notebook checks. A changed or missing file, unsupported number, invalid comparison or unresolved flag blocks release.

## Verify the written explanations

Run `python -B docs/tools/check_readability.py README.md` to locate passages that may need editing. Use the [reader questions](templates/comprehension-review.md) before showing the reviewer the underlying data. Save the interpretation, independent calculation and corrections in the [reading record](../review/reading.md). Check every linked data file and the report at both desktop and mobile widths before renewing the editorial decision in review.json.

The release check runs `python scripts/verify_captions.py`. It recalculates the three series for all 16 years against 2019, checks the two directions in the violent-crime example and compares the seven approved caption examples with data and HTML. For a deliberate rewrite, review the example against the data and update the corresponding wording in the script. The check addresses the selected comparisons. It cannot decide whether readers understand new prose. Rebuild the PDF and inspect each chart and caption together.
