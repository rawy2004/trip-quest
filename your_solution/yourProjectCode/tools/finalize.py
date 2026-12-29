"""usage: finalize.py <sid> feasible <plan.json>
          finalize.py <sid> infeasible <meta.json>  (meta: violated_constraints, question_for_human, destination,
                                                     alternatives: [{plan: path, relaxes: [..]}])"""
import sys
from common import *
sid, kind, path = sys.argv[1:4]
out = os.path.join(ROOT, 'your_solution', 'outputs', f'trip_plan_{sid}.json')
if kind == 'feasible':
    save(out, load(path))
else:
    m = load(path); alts = []
    for a in m.pop('alternatives'):
        p = load(a['plan']); p.pop('scenario_id'); p['status'] = 'feasible'; p['relaxes'] = a['relaxes']; alts.append(p)
    save(out, {'scenario_id': sid, 'status': 'infeasible', 'destination': m.pop('destination'), **m, 'alternatives': alts})
