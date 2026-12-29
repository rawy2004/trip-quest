"""usage: check.py <sid> <plan.json> [relax,...] . Validator constraints + gaps the validator ignores."""
import sys, json, copy
from common import *

def check(scn, plan, relax=()):
    p = copy.deepcopy(plan); p['_relax'] = list(relax); p.setdefault('budget', {'total': -1})
    fails = []; V.compute(W, scn, p, fails)
    computed = p.get('_computed', {})
    fails = [f for f in fails if not f.startswith('budget: הסכום')]
    ids = p.get('traveler_ids') or [t['id'] for t in scn['travelers']]
    gaps = []
    full = [d['date'] for d in _dates(scn)][1:-1]
    for date in full:
        items = next((d['items'] for d in p.get('days', []) if d['date'] == date), [])
        for i in ids:
            if not any(i in it['traveler_ids'] for it in items): gaps.append(f'{i} has nothing on {date}')
    notes = p.get('tradeoffs', [])
    for n, x in enumerate(notes):
        if not (isinstance(x, dict) and all(x.get(k) for k in ('issue', 'decision', 'reason'))):
            fails.append(f'schema: tradeoffs[{n}] must be an object with issue, decision, reason')
    text = json.dumps(notes, ensure_ascii=False)
    every = [d['date'] for d in _dates(scn)]
    for date in (every[0], every[-1]):
        if not any(d['items'] for d in p.get('days', []) if d['date'] == date) and date not in text:
            gaps.append(f'travel day {date} is empty and no tradeoff names it (YYYY-MM-DD)')
    return {'hard_failures': fails, 'gaps': gaps, 'computed': computed, 'wish_warnings': V.soft_checks(W, scn, p)}

def _dates(scn):
    a, b = V.d_of(scn['trip']['start_date']), V.d_of(scn['trip']['end_date'])
    return [{'date': str(a + V.dt.timedelta(days=k)), 'weekday': V.dow(a + V.dt.timedelta(days=k))} for k in range((b - a).days + 1)]

if __name__ == '__main__':
    r = sys.argv[3].split(',') if len(sys.argv) > 3 else []
    print(json.dumps(check(scenario(sys.argv[1]), load(sys.argv[2]), r), ensure_ascii=False, indent=1))
