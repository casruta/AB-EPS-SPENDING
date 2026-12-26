"""Summarize the clean data in data/exploration/README.md and draw its overview chart.

Every number in the summary is calculated here. Use --check to confirm that the
saved summary still matches the data.
"""
import argparse

import pandas as pd

from analyse import CLEAN, ROOT
from figures import SCREEN, STYLE, axis, font_manager, footer, header, plt

OUT = ROOT / "data/exploration"
CITIES = ("Edmonton", "Calgary")


def load(name, index="year"):
    return pd.read_csv(CLEAN / f"{name}.csv").set_index(index).sort_index()


def table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] + ["---:"] * (len(headers) - 1)) + " |"]
    return "\n".join(lines + ["| " + " | ".join(map(str, row)) + " |" for row in rows])


def signed(value, digits=1):
    return f"{value:+.{digits}f}%".replace("-", "−")


def change(series, start, end):
    return 100 * (series[end] / series[start] - 1)


def summary():
    crime = load("crime_by_year", ["city", "year"])
    panel = load("spending_and_crime_panel", ["series", "year"])
    returns = load("municipal_returns_police_spending", ["city", "year"]).consolidated_police_expense_cad
    service = {"Edmonton": load("edmonton_police_spending").gross_actual_cad,
               "Calgary": load("calgary_police_spending").gross_actual_cad}
    alberta = load("alberta_police_spending_and_grants").consolidated_police_services_cad
    offences = load("crime_selected_offences", ["city", "violation", "year"])["count"]
    budget = load("edmonton_police_budget_and_funding").gross_budget_cad.dropna()
    staff = load("police_staffing", ["city", "year"])
    checks = load("edmonton_police_spending_source_check")

    ranges = []
    for city in (*CITIES, "Alberta"):
        for column, label in (("violent_rate", "violent"), ("nonviolent_rate", "nonviolent")):
            rate = crime.loc[city, column]
            ranges.append([f"{city}, {label}", f"{rate.min():,.0f} ({rate.idxmin()})", f"{rate.max():,.0f} ({rate.idxmax()})",
                           f"{rate[2025]:,.0f}", signed(change(rate, 2024, 2025))])
    jumps = []
    for name, series in [("Edmonton police spending", service["Edmonton"]), ("Calgary police spending", service["Calgary"]),
                         ("Combined provincial and local spending in Alberta", alberta),
                         *[(f"{city} violent-crime rate", crime.loc[city, "violent_rate"]) for city in CITIES],
                         *[(f"{city} nonviolent-crime rate", crime.loc[city, "nonviolent_rate"]) for city in CITIES]]:
        growth = 100 * series.pct_change(fill_method=None)
        year = growth.abs().idxmax()
        jumps.append([name, year, signed(growth[year]), f"{growth.abs().median():.1f}%"])
    ratio = {city: (returns[city] / service[city]).dropna() for city in CITIES}
    threats = offences["Edmonton", "Uttering threats"]
    child = offences["Edmonton"].xs("Child Sexual Abuse and Exploitation Material (Making or Distributing)")
    shop = offences["Edmonton", "Shoplifting $5,000 or under"]
    over = service["Edmonton"].reindex(budget.index) > budget
    survey = staff.loc["Edmonton"].pas_published_population[2025]
    crime_pop = crime.loc["Edmonton"].population[2025]
    largest_year = checks.difference_cad.abs().idxmax()
    largest = checks.loc[largest_year]
    per_person = {city: panel.loc[name].real_pc for city, name in zip(CITIES, ("Edmonton EPS", "Calgary CPS"))}

    return f"""# What the data show

This page looks at the clean data before any statistical analysis: how far each measure goes back, how much it moves and where to be careful. The [report](../../README.md) answers the research question.

![Four line charts compare Edmonton and Calgary from 2010 to 2025. Police spending rises in both cities before inflation. After inflation, spending per resident is lower in 2025 than in 2019 in both. Edmonton has the higher violent and nonviolent crime rates in every year.](overview.png)

Edmonton is the solid line and Calgary the dashed line. Calgary has no comparable spending figure for 2022, so its spending lines have a gap. The scales do not start at zero. [Data](../clean/spending_and_crime_panel.csv)

## Main patterns

- **Spending per resident peaked in {per_person['Edmonton'].idxmax()} in Edmonton and {per_person['Calgary'].idxmax()} in Calgary**, after inflation. By 2025 it was ${per_person['Edmonton'][2025]:.0f} in Edmonton and ${per_person['Calgary'][2025]:.0f} in Calgary, in 2025 dollars.
- **Edmonton’s violent-crime rate was highest in {crime.loc['Edmonton', 'violent_rate'].idxmax()}**, and its nonviolent-crime rate was highest in {crime.loc['Edmonton', 'nonviolent_rate'].idxmax()}.
- **Edmonton spent more than its approved police budget in {int(over.sum())} of the {len(over)} years from {budget.index[0]} to {budget.index[-1]}**: {', '.join(map(str, over[over].index))}. The largest gap in either direction was {(100 * (service['Edmonton'] / budget - 1)).abs().max():.1f}% of the budget.
- **Shoplifting reports in Edmonton rose from {shop[2021]:,.0f} in 2021 to {shop[2025]:,.0f} in 2025.** Online reporting may explain part of the increase.

## Lowest and highest crime rates, 1998–2025

Police-reported incidents per 100,000 residents, with the year in brackets.

{table(['Place and type of crime', 'Lowest', 'Highest', '2025', 'Change from 2024'], ranges)}

## Largest one-year changes

A jump far above the usual yearly change is worth checking against the source before drawing a conclusion. The last column is the middle value of all yearly changes, ignoring direction.

{table(['Measure', 'Year', 'Change from the year before', 'Usual yearly change'], jumps)}

- **Alberta, 2019.** Combined police spending rose from ${alberta[2018] / 1e9:.2f} billion to ${alberta[2019] / 1e9:.2f} billion. Statistics Canada’s notes do not explain the jump, so do not read it as a policy change. [Details](../metadata/province_dictionary.md)
- **Edmonton police spending, 2010.** The source changes in 2010, from the City Auditor to a review for the Police Commission. The Auditor’s own 2010 figure is ${checks.loc[2010].other_gross_cad / 1e6:.1f} million, close to the ${service['Edmonton'][2010] / 1e6:.1f} million used here, so the change of source does not explain the increase.
- **Edmonton, 2007.** Reports of uttering threats rose from {threats[2006]:,.0f} to {threats[2007]:,.0f} in the same year that the violent-crime rate jumped. The source does not say why.

## Where to be careful

- **Violent crime in 1998.** Edmonton recorded only {threats[1998]:,.0f} reports of uttering threats in 1998, then {threats[1999]:,.0f} in 1999. That suggests incomplete recording in the first year. The report starts in 2010, so it is not affected.
- **Child sexual abuse material.** Edmonton’s count went from {child[2022]:,.0f} in 2022 to {child[2023]:,.0f} in 2023 and {child[2024]:,.0f} in 2024, then back to {child[2025]:,.0f} in 2025. Referrals from the northern Alberta Internet Child Exploitation unit increased in 2023 and 2024. There are no rows before 2011.
- **City returns are not police service accounts.** Police expense in the cities’ returns to the province was {100 * (ratio['Edmonton'].min() - 1):.1f}% to {100 * (ratio['Edmonton'].max() - 1):.1f}% higher than Edmonton’s police service spending and {100 * (ratio['Calgary'].min() - 1):.1f}% to {100 * (ratio['Calgary'].max() - 1):.1f}% higher than Calgary’s. Do not switch between the two within one series.
- **Two population figures for 2025.** The staffing survey uses {survey:,.0f} Edmonton residents, {-100 * (survey / crime_pop - 1):.1f}% fewer than the {crime_pop:,.0f} behind the crime rates. Officers per resident look higher with the survey’s figure.
- **Publications disagree slightly.** The largest difference between two reports of Edmonton’s spending was ${abs(largest.difference_cad) / 1e6:.2f} million, or {abs(largest.difference_pct):.1f}%, in {largest_year}. [All comparisons](../clean/edmonton_police_spending_source_check.csv)
- **Missing years.** Calgary police spending is missing for 2022. Staffing is missing for 2020 and 2024 because the survey did not run. A blank number means unknown, never zero.
"""


def draw(theme=SCREEN):
    panel = load("spending_and_crime_panel", ["series", "year"])
    font_dir = ROOT / "docs/fonts"
    for font in font_dir.glob("*.ttf"):
        font_manager.fontManager.addfont(str(font))
    plt.style.use(STYLE)
    fig, axes = plt.subplots(2, 2, figsize=(6.4, 6.0), facecolor=theme["background"], layout="none")
    fig.subplots_adjust(left=.1, right=.965, top=.79, bottom=.1, hspace=.42, wspace=.28)
    header(fig, "Police spending and crime, 2010–2025", "Edmonton and Calgary police services", theme)
    panels = [("nominal_spending_cad", 1e6, "Spending, $ millions"), ("real_pc", 1, "Per resident, 2025 dollars"),
              ("violent_rate", 1, "Violent crime per 100,000"), ("nonviolent_rate", 1, "Nonviolent crime per 100,000")]
    styles = [("Edmonton", "Edmonton EPS", theme["colors"][0], "-"), ("Calgary", "Calgary CPS", theme["colors"][1], "--")]
    for ax, (column, scale, title) in zip(axes.flat, panels):
        axis(ax, theme)
        for city, series, color, dash in styles:
            values = panel.loc[series][column].reindex(range(2010, 2026)) / scale
            ax.plot(values.index, values, color=color, linestyle=dash, linewidth=1.6, label=city)
        ax.set_title(title, fontsize=10.8, color=theme["text"], loc="left", fontweight="normal")
        ax.set_xticks([2010, 2015, 2020, 2025])
        ax.set_xlim(2009.5, 2025.5)
        ax.yaxis.set_major_formatter(lambda value, _: f"{value:,.0f}")
    fig.legend(*axes.flat[0].get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(.025, .885), ncols=2,
               frameon=False, fontsize=10.8, labelcolor=theme["text"], handlelength=2.6)
    footer(fig, "Sources  ·  Police accounts and Statistics Canada", theme)
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / "overview.png", dpi=200, facecolor=theme["background"])
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the saved summary differs from the data")
    if parser.parse_args().check:
        if (OUT / "README.md").read_text(encoding="utf-8") != summary():
            raise SystemExit("data/exploration/README.md is out of date. Run python scripts/explore_data.py")
        print("The data summary matches the clean tables.")
    else:
        draw()
        (OUT / "README.md").write_text(summary(), encoding="utf-8")
        print("Wrote data/exploration/README.md and overview.png")
