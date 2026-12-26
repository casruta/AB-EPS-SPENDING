# Edmonton police spending data

This folder holds the data behind the [report](../README.md): police spending, crime, prices and staffing in Edmonton, with Calgary and Alberta for comparison. Start with [police spending matched to crime](clean/spending_and_crime_panel.csv), or read [what the data show](exploration/README.md).

## Tables

| Table | Years | Rows | Source |
| --- | --- | ---: | --- |
| [Police spending matched to crime, prices and population](clean/spending_and_crime_panel.csv) | 2010–2025 | 108 | Built from the other tables in this folder |
| [Crime counts, rates and severity by year](clean/crime_by_year.csv) | 1998–2025 | 84 | Statistics Canada tables 35-10-0183-01 and 35-10-0190-01 |
| [Violent crime split into 23 offences](clean/violent_crime_by_offence.csv) | 2019–2025 | 483 | Statistics Canada table 35-10-0183-01 |
| [Sixteen selected offences by year](clean/crime_selected_offences.csv) | 1998–2025 | 1,344 | Statistics Canada table 35-10-0183-01 |
| [Edmonton Police Service operating spending](clean/edmonton_police_spending.csv) | 2007–2025 | 19 | Edmonton Police Commission, Edmonton Police Service and City Auditor reports |
| [Edmonton Police Service budget, personnel costs and funding](clean/edmonton_police_budget_and_funding.csv) | 2007–2025 | 19 | Edmonton Police Commission, Edmonton Police Service and City Auditor reports |
| [Edmonton spending compared between publications](clean/edmonton_police_spending_source_check.csv) | 2010–2025 | 10 | Edmonton Police Commission, Edmonton Police Service and City Auditor reports |
| [Edmonton police spending before 2007, on a different basis](clean/edmonton_police_spending_1999_2006.csv) | 1999–2006 | 8 | City of Edmonton audit, council and budget documents |
| [Calgary Police Service operating spending](clean/calgary_police_spending.csv) | 2010–2025 | 16 | Edmonton Police Commission review, City of Calgary and Calgary Police Service reports |
| [Police spending in Edmonton’s and Calgary’s returns to the province](clean/municipal_returns_police_spending.csv) | 2009–2025 | 34 | Alberta municipal financial and statistical data |
| [Combined provincial and local police spending, and provincial grants](clean/alberta_police_spending_and_grants.csv) | 2008–2025 | 18 | Statistics Canada table 10-10-0005-01 and Alberta grant payment disclosures |
| [Alberta government spending on contract policing](clean/alberta_contract_policing_spending.csv) | 2010–2025 | 16 | Alberta ministry annual reports |
| [Extra contract policing spending in 2021/22](clean/alberta_contract_policing_contingency.csv) | 2021 | 1 | Alberta ministry annual report, 2021/22 |
| [Consumer prices in Edmonton, Calgary and Alberta](clean/consumer_price_index.csv) | 2007–2025 | 57 | Statistics Canada table 18-10-0005-01 |
| [Police officers and other staff](clean/police_staffing.csv) | 2007–2025 | 38 | Statistics Canada table 35-10-0077-01 |

The [catalog](catalog.csv) adds source links, the columns that identify each row and the script that builds each table. The [data dictionary](data_dictionary.csv) gives the type, unit and meaning of every column, and explains blanks.

## Folders

| Folder | What it holds |
| --- | --- |
| [clean](clean/) | Tables ready to use. |
| [raw](raw/) | Values copied from the original publications. Never edit these. |
| [metadata](metadata/) | Source links, page numbers, retrieval records and file fingerprints. |
| [exploration](exploration/) | Ranges, large changes, gaps and cautions. |

Calculated results, such as correlations and percentage changes, are in [output/tables](../output/tables/).

## Use the data

Every clean table is a plain CSV with one header row. Join tables on `city` and `year`.

```python
import pandas as pd

crime = pd.read_csv("data/clean/crime_by_year.csv")
prices = pd.read_csv("data/clean/consumer_price_index.csv")
crime.merge(prices, on=["city", "year"])
```

- A blank number means the value is unknown. It never means zero.
- Column names ending in `_cad` are in current Canadian dollars, before adjusting for inflation.
- Do not add the seven spending series in the matched table together. Some count the same money.

## Check or rebuild

```sh
python scripts/check_data.py
python scripts/explore_data.py --check
```

The first command checks that every table is listed, described, sourced and tidy. The second checks that the summary matches the data. To rebuild the tables from the originals, follow the [reproduction guide](../docs/reproduction.md). Statistics Canada, the Government of Alberta and the municipal publishers keep their own terms of use.

## Earlier file names

The tables were renamed in December 2026. No values changed. Two columns, `geography` and `municipality`, became `city`.

| Earlier name | Current name |
| --- | --- |
| matched_annual_panel.csv | [spending_and_crime_panel.csv](clean/spending_and_crime_panel.csv) |
| crime_service_year.csv | [crime_by_year.csv](clean/crime_by_year.csv) |
| crime_violent_composition.csv | [violent_crime_by_offence.csv](clean/violent_crime_by_offence.csv) |
| spending_annual.csv | [edmonton_police_spending.csv](clean/edmonton_police_spending.csv) |
| spending_operating_details.csv | [edmonton_police_budget_and_funding.csv](clean/edmonton_police_budget_and_funding.csv) |
| spending_reconciliations.csv | [edmonton_police_spending_source_check.csv](clean/edmonton_police_spending_source_check.csv) |
| spending_archival.csv | [edmonton_police_spending_1999_2006.csv](clean/edmonton_police_spending_1999_2006.csv) |
| peer_spending.csv | [calgary_police_spending.csv](clean/calgary_police_spending.csv) |
| spending_fir_comparator.csv | [municipal_returns_police_spending.csv](clean/municipal_returns_police_spending.csv) |
| province_annual.csv | [alberta_police_spending_and_grants.csv](clean/alberta_police_spending_and_grants.csv) |
| province_contract_actual.csv | [alberta_contract_policing_spending.csv](clean/alberta_contract_policing_spending.csv) |
| province_contract_contingency.csv | [alberta_contract_policing_contingency.csv](clean/alberta_contract_policing_contingency.csv) |
| context_cpi.csv | [consumer_price_index.csv](clean/consumer_price_index.csv) |
| context_staff.csv | [police_staffing.csv](clean/police_staffing.csv) |

The three `peer_*` tables held calculated results. They are now `edmonton_calgary_*` in [output/tables](../output/tables/).
