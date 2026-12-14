"""Replicate the timing comparisons without the production model code."""
from math import log
from statistics import correlation

from audit_finance import by_year, read, verify


def outcomes():
    years = range(2010, 2026)
    rates = by_year("data/clean/crime_service_year.csv", years, city="Edmonton")
    rate = {y: float(r["violent_rate"]) for y, r in rates.items()}
    changes = by_year("output/tables/budget_and_crime_by_year.csv", years[1:])
    events = {}
    for y, row in changes.items():
        same = rate[y] < rate[y-1]
        verify(row, "violent_fell_same", int(same))
        verify(row, "violent_same_change_pct", 100 * (rate[y] / rate[y-1] - 1))
        if y+1 not in rate:
            if any(row[k] for k in ("violent_next_rate", "violent_fell_next", "violent_fell_both",
                                    "violent_next_change_pct", "violent_net_change_pct")):
                raise ValueError("Missing follow-up must remain empty")
            continue
        later = rate[y+1] < rate[y]
        verify(row, "violent_fell_next", int(later))
        verify(row, "violent_fell_both", int(same and later))
        verify(row, "violent_next_change_pct", 100 * (rate[y+1] / rate[y] - 1))
        verify(row, "violent_net_change_pct", 100 * (rate[y+1] / rate[y-1] - 1))
        events[y] = (1, same, later, same and later, same or later, rate[y+1] < rate[y-1])
    for key, expected in [
        (None, (14, 8, 8, 4, 12, 7)),
        ("budget_rose", (13, 8, 8, 4, 12, 7)),
        ("real_budget_per_resident_rose", (9, 6, 7, 4, 9, 7)),
        ("real_actual_per_resident_rose", (10, 7, 6, 4, 9, 6)),
    ]:
        matches = [e for y, e in events.items() if key is None or changes[y][key] == "1"]
        counts = tuple(map(sum, zip(*matches)))
        if counts != expected:
            raise ValueError(f"{key} counts changed to {counts}")
        print(key or "all complete windows", counts)


def associations(series):
    panel = by_year("data/clean/matched_annual_panel.csv", range(2010, 2026), series=series)

    def growth(field, excluded):
        levels = {y: float(r[field]) for y, r in panel.items() if r[field] and y not in excluded}
        return {y: log(v / levels[y-1]) for y, v in levels.items() if y-1 in levels}

    checked = 0
    for table in ("associations", "additional_checks", "sensitivity", "omitted_years"):
        for row in read(f"output/tables/{table}.csv"):
            if row["series"] != series or row["outcome"] != "violent":
                continue
            variant = row.get("variant", "")
            timing = row["timing"]
            if timing not in ("same year", "next year") and variant != "reversed ordering":
                continue
            excluded = {int(row["omitted_raw_year"])} if table == "omitted_years" else set()
            if variant == "omit pandemic":
                excluded = {2020, 2021}
            elif variant == "before 2020":
                excluded = set(range(2020, 2026))
            elif variant == "exclude latest":
                excluded = {2025}
            field = {"province CPI": "pc_using_ab_cpi", "real total": "real_total",
                     "nominal per resident": "nominal_pc", "lower population bound": "real_pc_high",
                     "upper population bound": "real_pc_low"}.get(variant, "real_pc")
            x, z = growth(field, excluded), growth("violent_rate", excluded)
            if variant.startswith("omit spending change in "):
                x.pop(int(variant[-4:]), None)
            if variant == "reversed ordering":
                x, z = z, x
            lag = int(timing != "same year")
            pairs = [(x[y], z[y+lag]) for y in x if y+lag in z]
            verify(row, "n", len(pairs))
            verify(row, "pearson_r", correlation(*zip(*pairs)))
            checked += 1
    print(series, checked, "correlations verified")
    return checked


if __name__ == "__main__":
    outcomes()
    for city in ("Edmonton EPS", "Calgary CPS"):
        if associations(city) != 55:
            raise ValueError(f"Unexpected number of comparisons for {city}")
