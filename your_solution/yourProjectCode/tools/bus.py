"""Message bus: every message goes through the travel agent and is logged.
usage: bus.py <sid> <agent> <action> <round> <summary> [payload.json]"""
import sys, os, shutil, hashlib
from common import *
ACTIONS = {'propose', 'veto', 'revise', 'approve', 'escalate'}
AGENTS = {'travel_agent', 'eligibility', 'logistics', 'activities', 'auditor'}

def post(sid, agent, action, rnd, summary, payload=None):
    assert agent in AGENTS and action in ACTIONS, 'unknown agent/action'
    assert 1 <= rnd <= 3, 'round limit is 3: escalate instead'
    run = os.path.join(ROOT, 'your_solution', 'outputs', 'runs', sid)
    tp = os.path.join(ROOT, 'your_solution', 'outputs', f'trace_{sid}.json')
    trace = load(tp) if os.path.exists(tp) else []
    e = {'step': len(trace) + 1, 'agent': agent, 'action': action, 'summary': summary, 'round': rnd}
    if payload:
        dst = os.path.join(run, f"{e['step']:02d}_{agent}_{action}.json")
        os.makedirs(run, exist_ok=True); shutil.copy(payload, dst)
        e['payload'] = os.path.relpath(dst, os.path.join(ROOT, 'your_solution', 'outputs'))
        e['sha256'] = hashlib.sha256(open(dst, 'rb').read()).hexdigest()[:16]
    save(tp, trace + [e])

if __name__ == '__main__':
    a = sys.argv
    post(a[1], a[2], a[3], int(a[4]), a[5], a[6] if len(a) > 6 else None)
