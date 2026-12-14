"""Recalculate Edmonton comparisons from source-keyed clean rows, independently of plotting."""
import argparse
import csv
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'docs/tools'))
from check_release import check, claim, changes
from check_statistics import reconcile
from metrics import constant_dollars, ratio, window

YEARS = (2019, 2025)
OUT = ROOT / 'output/tables'
PANEL = 'data/clean/matched_annual_panel.csv'
MIX = 'data/clean/crime_violent_composition.csv'
STAFF = 'data/clean/context_staff.csv'


def read(path):
    with (ROOT / path).open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def same(actual, expected):
    if expected is None:
        if actual != '':
            raise ValueError("Growth from a zero base must be blank")
    elif not math.isclose(float(actual), expected, abs_tol=1e-6, rel_tol=1e-8):
        raise ValueError(f"Published {actual} differs from {expected}")


def build():
    annual = {int(r['year']): r for r in read(PANEL) if r['series'] == 'Edmonton EPS'}
    staff = {int(r['year']): int(r['actual_officers']) for r in read(STAFF) if r['geography'] == 'Edmonton' and int(r['year']) in YEARS}
    pairs = {}
    for y in YEARS:
        r = annual[y]
        if (r['city'], r['period_basis'], r['finance_status']) != ('Edmonton', 'calendar year', 'actual'):
            raise ValueError("Check EPS coverage")
        pop = int(r['population'])
        source = f'{PANEL}#Edmonton EPS/{y}'
        def add(key, label, unit, value, prices='none', numerator=None, scale=1,
                origin=source, coverage='EPS operations'):
            obs = dict(metric=label, unit=unit, geography='Edmonton', year=y, prices=prices,
                       source=origin, coverage=coverage, period_basis='calendar', status='observed',
                       denominator='none', value=value)
            if numerator is not None:
                obs.update(denominator='EPS service population', numerator=numerator, population=pop,
                           scale=scale, rounding=.005 if scale == 100000 else .000001)
            pairs.setdefault(key, []).append(obs)

        nominal = int(r['gross_actual_cad'])
        real = constant_dollars(nominal, r['cpi'], annual[2025]['cpi'])
        add('gross_actual_cad', 'Total EPS operating spending', 'CAD', nominal, 'current dollars')
        add('real_total', 'Total EPS operating spending', 'CAD', real, '2025 dollars')
        add('population', 'Population served', 'residents', pop)
        for key, amount, basis in [('nominal_pc', nominal, 'current dollars'), ('real_pc', real, '2025 dollars')]:
            same(r[key], amount / pop)
            add(key, 'EPS operating spending per resident', 'CAD per resident', amount / pop, basis, amount)
        origin = f'{STAFF}#Edmonton/{y} and {source}'
        add('staff', 'Sworn staffing', 'full-time equivalents', staff[y], origin=origin)
        add('officers_per_100k', 'Sworn staffing per 100,000 residents', 'full-time equivalents',
            ratio(staff[y], pop, 100000), numerator=staff[y], scale=100000, origin=origin)
        rows = [v for v in read(MIX) if v['city'] == 'Edmonton' and int(v['year']) == y]
        if len(rows) != 23:
            raise ValueError("Offence coverage changed")
        for field, total, bound in [('count', 'violent_count', 0), ('rate_per_100k', 'violent_rate', .12)]:
            reconcile([(v['ucr_code'], v[field]) for v in rows], r[total], rounding=bound)
        def offence(key, label, count, rate, origin):
            add(key+'_count', label, 'recorded incidents', int(count), origin=origin, coverage='UCR')
            add(key+'_rate', label, 'incidents per 100,000 residents', float(rate), numerator=int(count),
                scale=100000, origin=origin, coverage='UCR')
        for key in ['violent', 'nonviolent']:
            offence(key, key.capitalize()+' crime', r[key+'_count'], r[key+'_rate'], source)
        for v in rows:
            code = v['ucr_code']
            offence(code, v['violation'], v['count'], v['rate_per_100k'], f'{MIX}#Edmonton/{y}/{code} and {source}')

    records = {k: claim(k, *pair, small_base=20 if k.endswith('_count') else None)
               for k, pair in pairs.items()}
    spending = read(OUT/'fig0_spending.csv')
    if [r['measure'] for r in spending] != ['gross_actual_cad', 'real_total', 'population',
                                          'nominal_pc', 'real_pc', 'officers_per_100k']:
        raise ValueError('Spending labels no longer match the plotted rows')
    for row in spending:
        item = records[row['measure']]
        for field, name in [('year_2019','start'), ('year_2025','end'), ('change_pct','percent')]:
            same(row[field], item[name])
    bars = read(OUT/'fig2_violence_mix.csv')
    if {r['ucr_code'] for r in bars} != {r['ucr_code'] for r in rows} or len(bars) != len(rows):
        raise ValueError('Incomplete chart')
    for row in bars:
        for kind in ('count', 'rate'):
            item = records[row['ucr_code']+'_'+kind]
            same(row[kind+'_2019'], item['start'])
            same(row[kind+'_2025'], item['end'])
            same(row[kind+'_change_pct'], item['percent'])
            same(row['change' if kind == 'rate' else 'count_change'], item['difference'])
    net = records['violent_rate']['difference']
    parts = sum(records[k+'_rate']['difference'] for k in ('1430', '1420'))
    if net <= .12 or round(100 * parts / net) != 92:
        raise ValueError('Revisit net contribution claim')
    windows = [([2019], [2025]), ([2018], [2025]), ([2017,2018,2019], [2025]),
               ([2017,2018,2019], [2023,2024,2025]), ([2010], [2025])]
    windows += [([y-1], [y]) for y in range(2011, 2026)]
    lines = ['start_years,end_years,measure,start_mean,end_mean,change_pct']
    for a, b in windows:
        for field in ('real_pc', 'violent_rate', 'nonviolent_rate'):
            values = window({y:r[field] for y,r in annual.items()}, a, b)
            lines.append(f'{a[0]}-{a[-1]},{b[0]}-{b[-1]},{field},'
                         f'{values["start"]:.6f},{values["end"]:.6f},{values["percent"]:.6f}')
    return list(records.values()), '\n'.join(lines)+'\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--candidate', type=Path, help='Write proposed files outside the reviewed release')
    args = parser.parse_args()
    records, sensitivity = build()
    if args.candidate:
        dest = args.candidate
        dest.mkdir(parents=True, exist_ok=False)
        previous = json.loads((ROOT/'claims.json').read_text()) if (ROOT/'claims.json').exists() else []
        (dest/'changes.json').write_text(json.dumps(list(changes(previous, records)), indent=2))
        (dest/'claims.json').write_text(json.dumps(records, indent=2, ensure_ascii=False)+'\n', encoding='utf8')
        (dest/'headlines.txt').write_text(''.join(c['headline']+'\n' for c in records), encoding='utf8')
        (dest/'baseline_windows.csv').write_text(sensitivity)
    else:
        check(ROOT, records)
        if (OUT/'baseline_windows.csv').read_text() != sensitivity:
            raise ValueError('Stale baseline comparisons')
        print(f'Checked {len(records)} claims, chart inputs and 60 baseline comparisons.')
