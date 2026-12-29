"""usage: assemble.py <sid> <dest> <logistics.json> <activities.json> <out.json>. Budget and documents are computed by code."""
import sys
from common import *
from check import check

def assemble(sid, dest, lg, ac, travelers=None):
    ids = travelers or [t['id'] for t in scenario(sid)['travelers']]
    plan = {'scenario_id': sid, 'status': 'feasible', 'destination': dest,
            'transport': lg['transport'], 'lodging': lg['lodging'], 'days': ac['days'],
            'documents': [{'doc_id': d, 'traveler_ids': ids} for d in W.rules['destinations'][dest]['documents']],
            'tradeoffs': lg.get('tradeoffs', []) + ac.get('tradeoffs', [])}
    if travelers: plan['traveler_ids'] = travelers
    c = check(scenario(sid), plan, ['budget', 'passport', 'abroad_only', 'everyone_travels'])['computed']
    plan['budget'] = {'total': c['total'], 'by_category': c['by_category']}
    return plan

if __name__ == '__main__':
    sid, dest, lg, ac, out = sys.argv[1:6]
    save(out, assemble(sid, dest, load(lg), load(ac)))
