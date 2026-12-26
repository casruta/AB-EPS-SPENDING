"""Reconstruct EPS finance measures independently of the panel builder."""
import csv
from math import isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    with (ROOT / name).open(encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def by_year(name, years, **filters):
    rows = [r for r in read(name) if int(r["year"]) in years
            and all(r[k] == v for k, v in filters.items())]
    result = {int(r["year"]): r for r in rows}
    if len(rows) != len(years) or set(result) != set(years):
        raise ValueError(f"{name} has missing or duplicate years for {filters}")
    return result


def verify(row, key, expected):
    if not isclose(float(row[key]), expected, abs_tol=0.000001, rel_tol=1e-9):
        raise ValueError(f"{row.get('year')} {key} expected {expected}, found {row[key]}")


def audit():
    years = range(2010, 2026)
    price = by_year("data/clean/consumer_price_index.csv", years, city="Edmonton")
    crime = by_year("data/clean/crime_by_year.csv", years, city="Edmonton")
    expense = by_year("data/clean/edmonton_police_spending.csv", years)
    plan = by_year("data/clean/edmonton_police_budget_and_funding.csv", years)
    panel = by_year("data/clean/spending_and_crime_panel.csv", years, series="Edmonton EPS")
    changes = by_year("output/tables/budget_and_crime_by_year.csv", years[1:])
    cells = read("data/raw/spending/eps_fiscal_cells.csv")
    previous = {}
    for y in years:
        population = int(crime[y]["population"])
        cpi = float(price[y]["cpi_2002_100"])
        if population <= 0 or cpi <= 0:
            raise ValueError(f"Invalid denominator in {y}")
        factor = float(price[2025]["cpi_2002_100"]) / cpi
        verify(panel[y], "population", population)
        verify(panel[y], "cpi", cpi)
        values = {}
        for status in ("budget", "actual"):
            source = expense[y]["gross_source_id"]
            matches = [c for c in cells if c["source_id"] == source and c["year"] == str(y)
                       and c["measure"] == "gross" and c["status"] == status]
            if len(matches) != 1:
                raise ValueError(f"Expected one {status} cell for {source} in {y}")
            cell = matches[0]
            dollars = int(cell["original_text"].replace(",", "")) * int(cell["unit_multiplier"])
            values[status] = dollars
            values["real_" + status] = dollars * factor
            values["real_" + status + "_per_resident"] = dollars * factor / population
        verify(plan[y], "gross_budget_cad", values["budget"])
        verify(expense[y], "gross_actual_cad", values["actual"])
        for field, key in [("nominal_spending_cad", "actual"), ("real_total", "real_actual"),
                           ("real_pc", "real_actual_per_resident")]:
            verify(panel[y], field, values[key])
        if previous:
            row = changes[y]
            for key in ("budget", "real_budget"):
                verify(row, key + "_change_pct", 100 * (values[key] / previous[key] - 1))
            for key in ("budget", "real_budget_per_resident", "real_actual_per_resident"):
                field = "budget_cad" if key == "budget" else key
                verify(row, field, values[key])
                verify(row, "previous_" + field, previous[key])
                verify(row, key + "_rose", int(values[key] > previous[key]))
        previous = values
    print("Verified 32 gross EPS cells and 15 annual changes against Edmonton CPI and population.")


if __name__ == "__main__":
    audit()
