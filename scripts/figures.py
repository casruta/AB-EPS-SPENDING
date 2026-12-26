"""Build the seven README charts and their white-background print copies."""

import matplotlib
import numpy as np
import pandas as pd
import statsmodels.api as sm

matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.ticker import PercentFormatter

from analyse import BASE, OUT, ROOT, prep
import sys
sys.path.insert(0, str(ROOT / "docs/tools"))
from chart_labels import aligned_values, check_labels
from budget_and_crime import benchmarks, make
from report_tables import build

FIG = ROOT / "figures"
STYLE = ROOT / "docs/styles/velocity.mplstyle"
SCREEN = dict(background="#F7F4ED", text="#0B0C0F", muted="#5E5F66", grid="#D8D1C2",
            colors=("#1A3A6E", "#B23F15", "#356B4F"))
LIGHT = dict(background="#FFFFFF", text="#0B0C0F", muted="#5E5F66", grid="#D8D1C2",
             colors=("#1A3A6E", "#B23F15", "#356B4F"))
# Type roles match the 640-pixel design canvas in the harness.
TITLE, SUBTITLE, LABEL, NOTE = 18.72, 11.52, 10.8, 9.36
MUNICIPAL_SOURCE = "Sources  ·  EPS accounts and Statistics Canada"


def header(fig, title, subtitle, theme):
    # Use the same physical margins and type hierarchy for every chart.
    hf = fig.get_figheight() * 100
    fig.text(.035, 1-18/hf, title, size=TITLE, weight="bold", va="top", color=theme["text"])
    fig.text(.035, 1-56/hf, subtitle, size=SUBTITLE, va="top", color=theme["muted"])


def footer(fig, text, theme):
    fig.text(.035, 14/(fig.get_figheight()*100), text, size=NOTE, family="monospace", va="bottom", color=theme["muted"])


def axis(ax, theme, grid="y"):
    ax.set_facecolor(theme["background"])
    ax.tick_params(colors=theme["muted"], labelsize=LABEL, length=3)
    ax.grid(False)
    ax.grid(axis=grid, color=theme["grid"])
    for spine in ax.spines.values():
        spine.set_edgecolor(theme["grid"])


def save(fig, out, filename, theme):
    check_labels(fig, [t for ax in fig.axes for t in ax.texts if t.get_gid() == "bar-value"])
    fig.savefig(out / filename, dpi=200, facecolor=theme["background"],
                edgecolor=theme["background"], transparent=False)
    plt.close(fig)


def signed(value, decimals=1):
    if abs(value) < 0.5 * 10**-decimals:
        return f"{0:.{decimals}f}"
    return f"{value:+.{decimals}f}".replace("-", "−")


def horizontal_bars(ax, theme, labels, limits, ticks):
    axis(ax, theme, "x")
    ax.axvline(0, color=theme["muted"], lw=1, zorder=.5)
    ax.set_yticks(range(len(labels)), labels)
    ax.tick_params(axis="y", length=0, pad=6, colors=theme["text"])
    ax.set(xlim=limits, xticks=ticks)
    ax.invert_yaxis()


def value_bar(ax, y, value, color, theme, *, percent=True, height=.56, hatch=None):
    ax.barh(y, value, color=color, height=height, hatch=hatch,
            edgecolor=theme["background"], linewidth=0)
    labels = aligned_values(ax, [y], [value], horizontal=True, offset=53,
                            decimals=1 if percent else 2, suffix="%" if percent else "")
    labels[0].set_gid("bar-value")


def spending_table(annual):
    staff = benchmarks()
    endpoints = annual.loc[[2019, 2025], ["gross_actual_cad", "real_total", "population", "nominal_pc", "real_pc"]].copy()
    endpoints["officers_per_100k"] = [float(staff[f"officers_per_100k_{year}"]) for year in endpoints.index]
    result = endpoints.T.rename(columns={2019: "year_2019", 2025: "year_2025"})
    result["change_pct"] = 100 * (result.year_2025 / result.year_2019 - 1)
    return result.rename_axis("measure")


def spending(data, theme):
    fig, ax = plt.subplots(figsize=(6.4, 5.1))
    fig.subplots_adjust(left=.385, right=.85, bottom=.21, top=.78)
    header(fig, "Spending per person fell after inflation",
           "Edmonton police operating expenses and staffing, 2019 to 2025.\nInflation adjustments use Edmonton prices in 2025 dollars.", theme)
    labels = ["Total spending", "Total after inflation", "Population served",
              "Spending per person\nbefore inflation adjustment",
              "Inflation-adjusted\nspending per person", "Sworn officers\nper 100,000 residents"]
    horizontal_bars(ax, theme, labels, (-21, 47), [-20, -10, 0, 10, 20, 30, 40])
    for i, value in enumerate(data.change_pct):
        color = theme["colors"][1] if i in (0, 1, 3, 4) else theme["muted"]
        value_bar(ax, i, value, color, theme)
    ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
    ax.set_xlabel("Change since 2019")
    footer(fig, "Staffing uses full-time equivalents and same-year populations.\n" + MUNICIPAL_SOURCE, theme)
    return fig


def trends(tr, theme):
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    fig.subplots_adjust(left=.14, right=.7, bottom=.21, top=.76)
    header(fig, "Violent and nonviolent rates diverged",
           "Edmonton, 2010–2025. Each line shows change from its 2019 level.", theme)
    axis(ax, theme)
    ax.axvspan(2019.5, 2021.5, color=theme["muted"], alpha=.17, lw=0)
    ax.text(2020.5, 16, "2020–21", ha="center", size=NOTE)
    ax.axhline(0, color=theme["muted"], lw=1)
    series = [
        ("violent_rate", "Violent crime rate", "-", "o"),
        ("real_pc", "Real spending\nper person", "--", "s"),
        ("nonviolent_rate", "Nonviolent crime rate", "-.", "^"),
    ]
    for j, (name, label, style, marker) in enumerate(series):
        values = tr[name + "_change_pct"]
        ax.plot(tr.index, values, color=theme["colors"][j], ls=style, marker=marker, zorder=2)
        end = values.iloc[-1]
        ax.annotate(f"{label}\n{signed(end)}%", (tr.index[-1], end), xytext=(8, 0),
                    textcoords="offset points", va="center", size=LABEL)
    ax.set(xlim=(2009.7, 2025.3), xticks=[2010, 2015, 2019, 2022, 2025],
           ylim=(-41, 20), xlabel="Calendar year", ylabel="Change from 2019")
    ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
    footer(fig, "Shading marks 2020–21. Real spending adjusts for inflation.\n" +
           MUNICIPAL_SOURCE, theme)
    return fig


# Short chart labels retain the distinctions in the UCR categories.
OFFENCES = {
    110: "Homicide", 120: "Other offences causing death", 1210: "Attempted murder",
    1300: "Sexual offences before Jan 4, 1983", 1310: "Sexual assault, level 3",
    1320: "Sexual assault, level 2", 1330: "Sexual assault, level 1",
    130: "Sexual offences against children", 1410: "Aggravated assault (level 3)",
    1420: "Assault, level 2", 1430: "Assault, level 1", 135: "Assaults on peace officers",
    140: "Other assaults", 150: "Firearm use, discharge or pointing",
    160: "Robbery", 510: "Confinement or kidnapping", 170: "Abduction", 1620: "Extortion",
    1625: "Criminal harassment", 1627: "Uttering threats", 1626: "Harassing or indecent messages",
    190: "Sexual services offences", 180: "Other violent offences",
}


def offence_table(annual):
    source = pd.read_csv(ROOT / "data/clean/violent_crime_by_offence.csv")
    selected = source[(source.city == "Edmonton") & source.year.isin([2019, 2025])]
    rates = selected.pivot(index="ucr_code", columns="year", values="rate_per_100k")
    assert set(rates.index) == OFFENCES.keys() and rates.notna().all().all()
    # Published component rates are rounded independently to 0.01 per 100,000.
    for year in (2019, 2025):
        assert abs(rates[year].sum() - annual.loc[year, "violent_rate"]) <= .005 * (len(rates) + 1)
    rates["group"] = rates.index.map(OFFENCES)
    rates["change"] = (rates[2025] - rates[2019]).round(2)
    counts = selected.pivot(index="ucr_code", columns="year", values="count")
    for year in (2019, 2025):
        rates[f"count_{year}"] = counts[year]
    rates["count_change"] = counts[2025] - counts[2019]
    rates["count_change_pct"] = 100 * rates.count_change / counts[2019].where(counts[2019] > 0)
    rates["rate_change_pct"] = 100 * rates.change / rates[2019].where(rates[2019] > 0)
    return rates.rename(columns={2019: "rate_2019", 2025: "rate_2025"}).sort_values(
        "change", ascending=False)


def composition(bar, theme):
    fig, ax = plt.subplots(figsize=(6.4, 9.2))
    header(fig, "Assaults led the violent crime increase",
           "Edmonton police reports per 100,000 residents, 2019 to 2025.\n"
           "Bars show the difference in rates. The last column shows growth.", theme)
    fig.subplots_adjust(left=.035, right=.965, bottom=.145, top=.855)
    ax.set(xlim=(0, 600), ylim=(len(bar)-.5, -1.5))
    ax.axis("off")
    def cell(x, y, text, align="right", bold=False):
        ax.text(x, y, text, ha=align, va="center", size=NOTE,
                weight="bold" if bold else "normal", color=theme["text"])
    cell(0, -1, "Offence", "left", True)
    for x, title in [(288, "2019"), (348, "2025"), (510, "Difference"), (599, "Growth")]:
        cell(x, -1, title, bold=True)
    ax.vlines(402, -.45, len(bar)-.5, color=theme["muted"], lw=.75)
    factor = min(82 / max(bar.change.max(), 1), 50 / max(-bar.change.min(), 1))
    for i, row in enumerate(bar.itertuples()):
        ax.axhline(i-.5, color=theme["grid"], lw=.55)
        cell(0, i, row.group, "left")
        cell(288, i, f"{row.rate_2019:.2f}")
        cell(348, i, f"{row.rate_2025:.2f}")
        ax.barh(i, row.change * factor, left=402, height=.53,
                color=theme["colors"][int(row.change < 0)], linewidth=0)
        cell(528, i, signed(row.change, 2))
        cell(599, i, "n/a" if pd.isna(row.rate_change_pct) else signed(row.rate_change_pct) + "%")
    footer(fig, "Level 1 is common assault. Level 2 covers assault involving a\n"
           "weapon, bodily harm, choking, suffocation or strangulation.\n"
           "Growth is n/a when the starting rate is zero.\n"
           "Source  ·  Statistics Canada, Uniform Crime Reporting Survey", theme)
    return fig


def annual_budget_and_crime(rows, theme):
    fig = plt.figure(figsize=(6.4, 6.3))
    header(fig, "Police budget and violent crime by year",
           "Percentage change from the previous year in Edmonton.", theme)
    ax = fig.add_axes([.035, .12, .93, .74])
    ax.set_axis_off()
    ax.set(xlim=(0, 1), ylim=(len(rows)-.45, -1.98))
    positions = [.09, .32, .56, .84]
    for x, title in zip(positions, ["Budget\nyear", "Nominal\nbudget", "Budget after\ninflation", "Violent-crime\nrate"]):
        ax.text(x, -1.33, title, ha="center", va="center", size=LABEL, weight="bold")
    ax.axvline(.18, color=theme["grid"], lw=1)
    ax.axvline(.70, color=theme["grid"], lw=1)
    for i, row in enumerate(rows):
        ax.axhline(i-.5, color=theme["grid"], lw=.7)
        ax.text(positions[0], i, str(row["year"]), ha="center", va="center", size=LABEL)
        for x, field in zip(positions[1:], ["budget_change_pct", "real_budget_change_pct",
                                            "violent_same_change_pct"]):
            ax.text(x, i, signed(float(row[field]), 2) + "%", ha="center", va="center", size=LABEL)
    footer(fig, "The approved gross operating budget is adjusted using Edmonton CPI.\n"
           "Violent crime counts reported incidents per 100,000 residents.\n"
           "Sources  ·  EPS budgets and Statistics Canada price and crime data", theme)
    return fig


def timing(pairs, theme):
    fig, axes = plt.subplots(1, 2, figsize=(6.4, 6.85), sharey=True)
    fig.subplots_adjust(left=.13, right=.965, top=.763, bottom=.285, wspace=.09)
    header(fig, "A weaker link with next year’s change",
           "Edmonton, 2010–2025. Each dot pairs annual changes in spending\n"
           "and the violent-crime rate. The diamond marks 2022 spending.", theme)
    blue, gold, _ = theme["colors"]
    for ax, column, label in zip(axes, ["same_year_violent_log_change_100", "next_year_violent_log_change_100"],
                                 ["Crime that year", "Crime the next year"]):
        axis(ax, theme, "both")
        ax.set(xlim=(-11, 6), ylim=(-10, 23), xticks=[-10, -5, 0, 5], yticks=[-10, -5, 0, 5, 10, 15, 20])
        ax.axhline(0, lw=.9, color=theme["muted"])
        ax.axvline(0, lw=.9, color=theme["muted"])
        selected = pairs.dropna(subset=[column]).set_index("end_year_spending")
        x, y = selected.spending_log_change_100, selected[column]
        ax.set_title(f"{label}\n{len(x)} observations", size=SUBTITLE, weight="bold",
                     color=theme["text"], loc="center", pad=10)
        for years, color, style in [(selected.index, blue, "-"), (selected.index.drop(2022), gold, "--")]:
            # Restrict each fitted segment to its own observed spending range.
            xp = x.loc[years]
            grid = np.linspace(xp.min(), xp.max(), 101)
            fit = sm.OLS(y.loc[years], sm.add_constant(xp)).fit(cov_type="HC3", use_t=True)
            prediction = fit.get_prediction(sm.add_constant(grid))
            if 2022 in years:
                lower, upper = prediction.conf_int().T
                ax.fill_between(grid, lower, upper, color=color, alpha=.18, lw=0, zorder=0)
            ax.plot(grid, prediction.predicted_mean, color=color, ls=style)
        others = selected.index.drop(2022)
        ax.scatter(x.loc[others], y.loc[others], color=blue, s=27,
                   edgecolors=theme["background"], linewidth=.6, zorder=3)
        ax.scatter(x.loc[2022], y.loc[2022], color=gold, marker="D", s=45, zorder=4)
        ax.annotate("2022", (x.loc[2022], y.loc[2022]), xytext=(8, 4), textcoords="offset points",
                    size=LABEL, weight="bold")
        offset = ax.get_position().x0
        for ypos, subset, description, color, style in [
            (.177, selected.index, "All years", blue, "-"),
            (.138, others, "Excluding 2022", gold, "--"),
        ]:
            r = x.loc[subset].corr(y.loc[subset])
            fig.add_artist(plt.Line2D([offset, offset+.045], [ypos, ypos], transform=fig.transFigure,
                                      color=color, linestyle=style))
            fig.text(offset+.055, ypos, f"{description}   r = {signed(r, 2)}", size=LABEL, va="center")
    axes[0].set_ylabel("Change in violent-crime rate")
    fig.text(.545, .22, "Change in real spending per person", ha="center", size=SUBTITLE)
    footer(fig, "Right of zero, spending rose. Above zero, crime rose. Axes use\n"
           "100 × log changes, approximately percentages. Shading shows the\n"
           "approximate 95% interval for the full-sample fitted mean.\n" +
           MUNICIPAL_SOURCE, theme)
    return fig


def slowdowns(data, theme):
    fig = plt.figure(figsize=(6.4, 5.35))
    header(fig, "Growth slowed in all six cases",
           "Edmonton, 2010–2025. Annual change in the violent-crime rate\n"
           "in years when it rose, and in the year that followed.", theme)
    blue, _, _ = theme["colors"]
    for j, (increased, label) in enumerate([(True, "Spending rose"), (False, "Spending fell")]):
        group = data[(data.real_spending_per_resident_growth_pct > 0) == increased]
        y = .645 - .316*j
        fig.text(.034, y+.084, label, weight="bold", size=SUBTITLE)
        ax = fig.add_axes([.235, y-.165, .695, .23])
        axis(ax, theme, "x")
        ax.set(xlim=(-7.6, 18.5), xticks=[-5, 0, 5, 10, 15], ylim=(2.5, -.5))
        ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
        ax.tick_params(axis="x", labelbottom=bool(j), length=0)
        ax.set_yticks(range(len(group)), [f"{row.year} → {row.following_year}" for row in group.itertuples()])
        ax.tick_params(axis="y", colors=theme["text"], length=0, pad=10)
        ax.axvline(0, lw=1, color=theme["muted"])
        for i, row in enumerate(group.itertuples()):
            start, end = row.violent_rate_growth_pct, row.following_year_violent_rate_growth_pct
            ax.plot([start, end], [i, i], color=blue)
            ax.plot(start, i, marker="o", mec=blue, mfc=theme["background"], ms=7, mew=1.7)
            ax.plot(end, i, marker="<", color=blue, ms=8)
            for value, direction in [(start, 1), (end, -1)]:
                ax.annotate(signed(value) + "%", (value, i), xytext=(7*direction, 0),
                            textcoords="offset points", ha="left" if direction > 0 else "right",
                            va="center", size=LABEL, annotation_clip=False,
                            bbox=dict(facecolor=theme["background"], edgecolor="none", pad=.35))
    footer(fig, "Circle = first year. Triangle = next year. Groups use\n"
           "inflation-adjusted spending per resident in the first year.\n" + MUNICIPAL_SOURCE, theme)
    return fig


def comparison(data, theme):
    fig = plt.figure(figsize=(6.4, 6.45))
    header(fig, "Cities saw opposite violent-crime trends",
           "Edmonton and Calgary, 2019 to 2025. Real spending adjusts for inflation.\n"
           "Crime rates measure reported incidents per 100,000 residents.", theme)
    ax = fig.add_axes([.42, .5, .43, .32])
    labels = ["Real police spending\nper resident", "Violent-crime rate", "Nonviolent-crime rate"]
    metrics = ["real_spending_per_resident_change_pct", "violent_rate_change_pct", "nonviolent_rate_change_pct"]
    horizontal_bars(ax, theme, labels, (-44, 20), [-40, -20, 0, 20])
    ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
    for j, city in enumerate(["Edmonton EPS", "Calgary CPS"]):
        for i, (field, series) in enumerate(zip(metrics, [1, 0, 2])):
            pos = i + (j - .5) * .35
            value_bar(ax, pos, data.loc[city, field], theme["colors"][series], theme,
                      height=.29, hatch="///" if j else None)
            ax.text(-.02, pos, city.split()[0], size=NOTE, ha="right", va="center",
                    transform=ax.get_yaxis_transform())
    ax.tick_params(axis="y", pad=68)
    fig.text(.035, .397, "Alberta spending per resident", size=SUBTITLE, weight="bold")
    fig.text(.035, .355, "These three measures overlap and cannot be added together.", size=LABEL)
    prov = fig.add_axes([.42, .124, .43, .199])
    programs = ["Alberta provincial and local", "Alberta government contract program", "Alberta municipal grant"]
    labels = ["Provincial and local total", "Contract policing and oversight", "Municipal grants"]
    horizontal_bars(prov, theme, labels, (-44, 20), [-40, -20, 0, 20])
    prov.xaxis.set_major_formatter(PercentFormatter(decimals=0))
    for i, item in enumerate(programs):
        value_bar(prov, i, data.loc[item, metrics[0]], theme["colors"][1], theme)
    footer(fig, "Sources  ·  EPS, Calgary police, Alberta and Statistics Canada", theme)
    return fig


def render():
    for font in sorted((ROOT / "docs/fonts").glob("*.ttf")):
        font_manager.fontManager.addfont(font)
    for family in ("Inter", "JetBrains Mono"):
        font_manager.findfont(family, fallback_to_default=False)
    panel = pd.read_csv(ROOT / "data/clean/spending_and_crime_panel.csv")
    edmonton = panel[panel.series == BASE].sort_values("year")
    annual = edmonton.set_index("year")
    resources = spending_table(annual)
    bar = offence_table(annual)
    tr = annual[["real_pc", "violent_rate", "nonviolent_rate"]]
    tr = 100 * tr / tr.loc[2019]
    # Keep the original index columns for existing consumers of the CSV.
    tr = tr.join((tr - 100).add_suffix("_change_pct"))
    z = prep(edmonton, "violent")
    dots = pd.DataFrame({"end_year_spending": z.index, "spending_log_change_100": 100*z.dx,
                         "same_year_violent_log_change_100": 100*z.dy,
                         "next_year_violent_log_change_100": 100*z.dy.shift(-1)}).dropna(
                             subset=["spending_log_change_100"])
    resources.to_csv(OUT / "fig0_spending.csv", float_format="%.10g")
    tr.to_csv(OUT / "fig1_trends.csv", float_format="%.8f")
    bar.to_csv(OUT / "fig2_violence_mix.csv", float_format="%.8f")
    dots.to_csv(OUT / "fig3_pairs.csv", index=False, float_format="%.8f")

    # Build from the same inputs as the reader tables even during a clean rebuild.
    tables = {t.file: pd.DataFrame(t.rows, columns=t.fields) for t in build()}
    episodes = tables["readme_3_slowdowns.csv"].drop(columns="following_year_outcome").astype(float)
    episodes[["year", "following_year"]] = episodes[["year", "following_year"]].astype(int)
    geos = tables["readme_4_geographies.csv"].set_index("source_series")
    geos = geos.filter(regex="_change_pct$").astype(float)
    charts = [
        (spending, resources, "00-spending.png"),
        (trends, tr, "01-edmonton-trends.png"),
        (composition, bar, "02-violence-mix.png"),
        (annual_budget_and_crime, make(), "03-crime-after-budget-increases.png"),
        (timing, dots, "04-spending-and-violence.png"),
        (slowdowns, episodes, "05-slowdowns.png"),
        (comparison, geos, "06-city-comparison.png"),
    ]
    for out, theme in ((FIG, SCREEN), (FIG / "print", LIGHT)):
        out.mkdir(parents=True, exist_ok=True)
        with plt.style.context(STYLE), plt.rc_context({
            "figure.constrained_layout.use": False,
            "text.color": theme["text"], "axes.labelcolor": theme["text"],
        }):
            for draw, data, filename in charts:
                save(draw(data, theme), out, filename, theme)


if __name__ == "__main__":
    render()
