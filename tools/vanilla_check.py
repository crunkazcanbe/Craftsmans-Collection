"""Flags our shaped/shapeless recipes that collide with a vanilla 1.12.2 recipe (ignoring metadata = conservative)."""
import json, zipfile, glob, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from core import _shrink
JAR = os.path.expanduser('~/.local/share/PrismLauncher/libraries/com/mojang/minecraft/1.12.2/minecraft-1.12.2-client.jar')
REC = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'resources', 'assets', 'craftsman', 'recipes')


def ing(v):
    if isinstance(v, list): return '|'.join(sorted(ing(x) for x in v))
    i = v['item'].replace('minecraft:', '')
    return i + (':' + str(v['data']) if 'data' in v else '')


def sigs(r, strip):
    def n(v): s = ing(v); return s.split(':')[0] if strip else s
    if r['type'].endswith('shapeless'):
        return [('S', tuple(sorted(n(x) for x in r['ingredients'])))]
    p = _shrink(r['pattern'])
    rows = tuple(tuple(n(r['key'][c]) if c != ' ' else '_' for c in row) for row in p)
    mir = tuple(tuple(reversed(row)) for row in rows)
    return [('P', rows), ('P', mir)]


van = {}
with zipfile.ZipFile(JAR) as z:
    for f in z.namelist():
        if f.startswith('assets/minecraft/recipes/') and f.endswith('.json'):
            r = json.loads(z.read(f))
            if 'pattern' not in r and 'ingredients' not in r: continue
            for s in sigs(r, True): van.setdefault(s, f.split('/')[-1])
bad = 0
for f in sorted(glob.glob(os.path.join(REC, '*.json'))):
    r = json.load(open(f))
    for s in sigs(r, True):
        if s in van:
            print('VANILLA CLASH?', os.path.basename(f), '~', van[s]); bad += 1; break
print(bad, 'possible clashes')
