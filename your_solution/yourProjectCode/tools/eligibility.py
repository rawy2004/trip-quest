"""usage: eligibility.py <sid>. A lower bound can only RULE OUT a destination; it never proves feasibility."""
import sys, json, itertools
from common import *

def analyse(scn):
    ids = [t['id'] for t in scn['travelers']]
    start, end = V.d_of(scn['trip']['start_date']), V.d_of(scn['trip']['end_date'])
    nights = (end - start).days
    out = {}
    for dest in scn['destinations_allowed']:
        info = W.rules['destinations'][dest]; reasons = []
        if scn.get('abroad_only') and not info['abroad']: reasons.append('abroad_only')
        rule = info.get('passport')
        if rule:
            need = V.add_months(end, rule['min_validity_months_after_departure']) if rule['type'] == 'schengen' else end
            for t in scn['travelers']:
                if V.d_of(t['passport_expires']) < need:
                    reasons.append(f"passport: {t['id']} {t['passport_expires']} < {need}")
        fare = sum(min(x['price_pp'] for x in W.transport.values() if x['city'] == dest and x['direction'] == d and V.dow(day) in x['days'])
                   for d, day in (('outbound', start), ('return', end)))
        docs = sum(W.rules['documents'][d]['fee_pp_ils'] for d in info['documents'])
        local = info['local_transport_pp_per_day'] * (nights + 1)
        limits = [t['max_steps'] for t in scn['travelers'] if t['max_steps'] is not None]
        # cheapest lodging: every traveler may sit in any accessible hotel
        hotels = [h for h in W.hotels.values() if h['city'] == dest and (not limits or h['steps'] <= min(limits))]
        rooms = min(k * h['room_price_per_night']['double'] + (len(ids) - 2 * k) * h['room_price_per_night']['single']
                    for h in hotels for k in range(len(ids) // 2 + 1))
        # per person floor: half of the cheapest double
        share = min(min(h['room_price_per_night']['double'] / 2, h['room_price_per_night']['single']) for h in hotels) * nights
        lb = (fare + docs + local) * len(ids) + rooms * nights
        if lb > scn['group_budget_ils']: reasons.append(f"budget: lower bound {lb} > {scn['group_budget_ils']}")
        caps = {}
        for t in scn['travelers']:
            if t['personal_budget_ils'] is not None:
                p = fare + docs + local + share
                caps[t['id']] = {'lower_bound': p, 'cap': t['personal_budget_ils']}
                if p > t['personal_budget_ils']: reasons.append(f"personal budget: {t['id']} lower bound {p} > {t['personal_budget_ils']}")
        out[dest] = {'verdict': 'ruled_out' if reasons else 'not_ruled_out', 'reasons': reasons,
                     'group_lower_bound_ils': lb, 'personal': caps, 'documents': info['documents']}
    return out

if __name__ == '__main__':
    print(json.dumps(analyse(scenario(sys.argv[1])), ensure_ascii=False, indent=1))
