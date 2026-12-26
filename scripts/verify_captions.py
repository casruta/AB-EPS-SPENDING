"""Verify the fixed-year comparison, seven published examples and HTML caption text."""
import csv
from html.parser import HTMLParser
from math import isclose
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


class Paragraphs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.paragraph = None

    def handle_starttag(self, tag, attrs):
        if tag == 'p':
            self.paragraph = []

    def handle_data(self, data):
        if self.paragraph is not None:
            self.paragraph.append(data)

    def handle_endtag(self, tag):
        if tag == 'p' and self.paragraph is not None:
            self.text.append(' '.join(''.join(self.paragraph).split()))
            self.paragraph = None


def data(path):
    with (ROOT / path).open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def check_examples(captions):
    """Bind each reviewed example to its own source, precision and direction."""
    def table(name, column):
        return {r[column]: r for r in data(f'output/tables/{name}.csv')}

    staffing = table('fig0_spending', 'measure')['officers_per_100k']
    trend = table('fig1_trends', 'year')['2025']
    extortion = table('fig2_violence_mix', 'ucr_code')['1620']
    budget = table('budget_and_crime_by_year', 'year')['2024']
    timing = table('fig3_pairs', 'end_year_spending')['2022']
    growth = table('readme_3_slowdowns', 'year')['2017']
    cities = table('readme_4_geographies', 'source_series')
    if not (float(timing['spending_log_change_100']) < 0
            and float(timing['same_year_violent_log_change_100']) > 0
            and float(timing['next_year_violent_log_change_100']) > 0):
        raise ValueError("Check Figure 5 spending and crime directions")
    examples = [
        [f"fell from {float(staffing['year_2019']):.1f} to {float(staffing['year_2025']):.1f}",
         f"a drop of {-float(staffing['change_pct']):.1f}%"],
        [f"remained {float(trend['violent_rate_change_pct']):.1f}% above its 2019 level"],
        [f"from {float(extortion['rate_2019']):.2f} to {float(extortion['rate_2025']):.2f}",
         f"increase of {float(extortion['change']):.2f} represents {float(extortion['rate_change_pct']):.1f}%"],
        [f"grew {float(budget['budget_change_pct']):.2f}% before inflation",
         f"{float(budget['real_budget_change_pct']):.2f}% after inflation",
         f"fell {-float(budget['violent_same_change_pct']):.2f}%"],
        ['fell after inflation in 2022', 'rose in both 2022 and 2023'],
        [f"rose {float(growth['violent_rate_growth_pct']):.1f}% in 2017",
         f"another {float(growth['following_year_violent_rate_growth_pct']):.1f}% in 2018"],
        [f"fell {-float(cities['Edmonton EPS']['real_spending_per_resident_change_pct']):.1f}% in Edmonton",
         f"{-float(cities['Calgary CPS']['real_spending_per_resident_change_pct']):.1f}% in Calgary"]
    ]
    for i, (caption, fragments) in enumerate(zip(captions, examples, strict=True), 1):
        if any(fragment not in caption for fragment in fragments):
            raise ValueError(f'Review example wording or data in Figure {i}')


def verify():
    annual = {int(r['year']):r for r in data('data/clean/spending_and_crime_panel.csv')
              if r['series'] == 'Edmonton EPS'}
    trend = data('output/tables/fig1_trends.csv')
    if [int(r['year']) for r in trend] != list(range(2010, 2026)):
        raise ValueError("Check Figure 2 coverage")
    for row in trend:
        for metric in ('violent_rate', 'nonviolent_rate', 'real_pc'):
            year = int(row['year'])
            pct = 100 * (float(annual[year][metric]) / float(annual[2019][metric]) - 1)
            if not isclose(pct, float(row[metric+'_change_pct']), abs_tol=1e-6):
                raise ValueError(f'Figure 2 baseline mismatch in {metric}, {year}')
    if not float(annual[2024]['violent_rate']) > float(annual[2025]['violent_rate']) > float(annual[2019]['violent_rate']):
        raise ValueError("The two comparisons in Figure 2 need review")
    report = (ROOT/'README.md').read_text(encoding='utf8')
    html = Paragraphs()
    html.feed((ROOT/'index.html').read_text(encoding='utf8'))
    captions = [s.split(' [',1)[0].replace('**','') for s in report.splitlines() if s.startswith('**Figure ')]
    published = [s for s in html.text if re.match(r'Figure \d+\.', s)]
    if len(captions) != 7 or len(published) != 7:
        raise ValueError('Expected seven figure captions')
    check_examples(captions)
    for i, (caption, rendered) in enumerate(zip(captions, published), 1):
        if not rendered.startswith(caption):
            raise ValueError(f'Figure {i} differs between README and HTML')
    print("Checked 48 fixed-year comparisons and seven examples against data and HTML.")


if __name__ == '__main__':
    verify()
