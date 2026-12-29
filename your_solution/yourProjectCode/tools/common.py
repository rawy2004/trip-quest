import importlib.util, json, os, itertools, datetime as dt
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
DATA = os.path.join(ROOT, 'instructions_and_data')
_s = importlib.util.spec_from_file_location('validate', os.path.join(DATA, 'selfValidationTool', 'validate.py'))
V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)
W = V.World(os.path.join(DATA, 'data'))

def load(p):
    with open(p, encoding='utf-8') as f: return json.load(f)

def save(p, o):
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f: json.dump(o, f, ensure_ascii=False, indent=1)

def scenario(sid): return load(os.path.join(DATA, 'scenarios', sid + '.json'))
