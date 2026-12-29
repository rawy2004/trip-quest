"""usage: brief.py <sid> <dest> logistics|activities . The only data a specialist may use."""
import sys, json
from common import *
sid, dest, role = sys.argv[1:4]
scn = scenario(sid)
limit = min([t['max_steps'] for t in scn['travelers'] if t['max_steps'] is not None], default=None)
pick = lambda d: [x for x in d.values() if x['city'] == dest]
out = {'scenario': scn, 'destination_rules': W.rules['destinations'][dest], 'timing': W.rules['timing']}
if role == 'logistics':
    out['transport'] = pick(W.transport)
    out['hotels'] = [h for h in pick(W.hotels) if limit is None or h['steps'] <= limit]
    out['activity_price_range_pp'] = sorted({a['price_pp'] for a in pick(W.acts)})
else:
    out['activities'] = pick(W.acts)
print(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
