"""Generator core: templates (our own cuboid models), multipart blockstates, item models, recipes, lang.
All geometry is authored here by us; vanilla textures are only *referenced* (minecraft:blocks/...), never shipped."""
import json, os, shutil, re

ROOT = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'resources', 'assets', 'craftsman')
MOD = 'craftsman'
BLOCKS, TPL, LANG, RECIPES, SIGS = [], {}, {}, {}, {}
TABS = {}

WOODS = ['oak', 'spruce', 'birch', 'jungle', 'acacia', 'dark_oak']
WOOD_TEX = {'oak': 'oak', 'spruce': 'spruce', 'birch': 'birch', 'jungle': 'jungle', 'acacia': 'acacia', 'dark_oak': 'big_oak'}
WOOD_META = {w: i for i, w in enumerate(WOODS)}
COLORS = ['white', 'orange', 'magenta', 'light_blue', 'yellow', 'lime', 'pink', 'gray', 'light_gray', 'cyan',
          'purple', 'blue', 'brown', 'green', 'red', 'black']
CTEX = {c: ('silver' if c == 'light_gray' else c) for c in COLORS}
CMETA = {c: i for i, c in enumerate(COLORS)}            # wool / terracotta / concrete meta
# name: (texture, item, meta, top texture)
STONES = {
    'stone': ('stone', 'stone', 0, 'stone'),
    'cobblestone': ('cobblestone', 'cobblestone', 0, 'cobblestone'),
    'mossy_cobblestone': ('cobblestone_mossy', 'mossy_cobblestone', 0, 'cobblestone_mossy'),
    'stone_bricks': ('stonebrick', 'stonebrick', 0, 'stonebrick'),
    'mossy_stone_bricks': ('stonebrick_mossy', 'stonebrick', 1, 'stonebrick_mossy'),
    'bricks': ('brick', 'brick_block', 0, 'brick'),
    'sandstone': ('sandstone_normal', 'sandstone', 0, 'sandstone_top'),
    'red_sandstone': ('red_sandstone_normal', 'red_sandstone', 0, 'red_sandstone_top'),
    'nether_bricks': ('nether_brick', 'nether_brick', 0, 'nether_brick'),
    'red_nether_bricks': ('red_nether_brick', 'red_nether_brick', 0, 'red_nether_brick'),
    'prismarine': ('prismarine_rough', 'prismarine', 0, 'prismarine_rough'),
    'prismarine_bricks': ('prismarine_bricks', 'prismarine', 1, 'prismarine_bricks'),
    'dark_prismarine': ('prismarine_dark', 'prismarine', 2, 'prismarine_dark'),
    'quartz': ('quartz_block_side', 'quartz_block', 0, 'quartz_block_top'),
    'granite': ('stone_granite_smooth', 'stone', 2, 'stone_granite_smooth'),
    'diorite': ('stone_diorite_smooth', 'stone', 4, 'stone_diorite_smooth'),
    'andesite': ('stone_andesite_smooth', 'stone', 6, 'stone_andesite_smooth'),
    'end_stone_bricks': ('end_bricks', 'end_bricks', 0, 'end_bricks'),
    'purpur': ('purpur_block', 'purpur_block', 0, 'purpur_block'),
}


def mc(t): return 'minecraft:blocks/' + t
def own(t): return MOD + ':blocks/' + t
def planks(w): return mc('planks_' + WOOD_TEX[w])
def log(w): return mc('log_' + WOOD_TEX[w])
def logtop(w): return mc('log_' + WOOD_TEX[w] + '_top')
def wool(c): return mc('wool_colored_' + CTEX[c])
def concrete(c): return mc('concrete_' + CTEX[c])
def stone(s): return mc(STONES[s][0])
def stonetop(s): return mc(STONES[s][3])

# ---------------------------------------------------------------- ingredients
def I(item, meta=None):
    d = {'item': item if ':' in item else 'minecraft:' + item}
    if meta is not None: d['data'] = meta
    return d
def I_planks(w): return I('planks', WOOD_META[w])
def I_log(w): return I('log', WOOD_META[w]) if WOOD_META[w] < 4 else I('log2', WOOD_META[w] - 4)
def I_slab(w): return I('wooden_slab', WOOD_META[w])
def I_stone(s): return I(STONES[s][1], STONES[s][2])
def I_wool(c): return I('wool', CMETA[c])
def I_carpet(c): return I('carpet', CMETA[c])
def I_dye(c): return I('dye', 15 - CMETA[c])
def I_terra(c): return I('stained_hardened_clay', CMETA[c])
def I_concrete(c): return I('concrete', CMETA[c])
def I_glasspane(c=None): return I('glass_pane') if c is None else I('stained_glass_pane', CMETA[c])


# ---------------------------------------------------------------- elements
FACES = ['down', 'up', 'north', 'south', 'west', 'east']


def _uv(f, t, face):
    x1, y1, z1 = f; x2, y2, z2 = t
    if face in ('down', 'up'): u, v = (x1, x2), (z1, z2)
    elif face in ('north', 'south'): u, v = (x1, x2), (16 - y2, 16 - y1)
    else: u, v = (z1, z2), (16 - y2, 16 - y1)
    def fit(a, b):
        if b - a > 16: return 0, 16
        if a < 0: return a + 16 if b <= 0 else 0, b + 16 if b <= 0 else b - a
        if b > 16: return a - 16 if a >= 16 else 16 - (b - a), b - 16 if a >= 16 else 16
        return a, b
    u = fit(*u); v = fit(*v)
    return [round(u[0], 3), round(v[0], 3), round(u[1], 3), round(v[1], 3)]


def el(f, t, tex='a', only=None, skip=(), down=None, up=None, side=None, rot=None, shade=True, tint=False):
    """cuboid in pixels; tex = texture var for all faces; down/up/side override per face group."""
    f = [round(x, 3) for x in f]; t = [round(x, 3) for x in t]
    faces = {}
    for fc in FACES:
        if only is not None and fc not in only: continue
        if fc in skip: continue
        tx = tex
        if fc == 'down' and down: tx = down
        elif fc == 'up' and up: tx = up
        elif fc not in ('down', 'up') and side: tx = side
        d = {'uv': _uv(f, t, fc), 'texture': '#' + tx}
        # cull only faces flush with the block boundary
        if (fc == 'down' and f[1] == 0) or (fc == 'up' and t[1] == 16) or (fc == 'north' and f[2] == 0) or \
           (fc == 'south' and t[2] == 16) or (fc == 'west' and f[0] == 0) or (fc == 'east' and t[0] == 16):
            if _full_face(f, t, fc): d['cullface'] = fc
        if tint: d['tintindex'] = 0
        faces[fc] = d
    e = {'from': f, 'to': t, 'faces': faces}
    if rot: e['rotation'] = rot
    if not shade: e['shade'] = False
    return e


def _full_face(f, t, fc):
    if fc in ('down', 'up'): return f[0] == 0 and t[0] == 16 and f[2] == 0 and t[2] == 16
    if fc in ('north', 'south'): return f[0] == 0 and t[0] == 16 and f[1] == 0 and t[1] == 16
    return f[2] == 0 and t[2] == 16 and f[1] == 0 and t[1] == 16


def box(x1, y1, z1, x2, y2, z2, tex='a', **k): return el([x1, y1, z1], [x2, y2, z2], tex, **k)


def mirror_x(els):
    out = []
    for e in els:
        e = json.loads(json.dumps(e))
        f, t = e['from'], e['to']
        e['from'], e['to'] = [16 - t[0], f[1], f[2]], [16 - f[0], t[1], t[2]]
        fs = e['faces']
        if 'west' in fs or 'east' in fs:
            w, ea = fs.pop('west', None), fs.pop('east', None)
            if w: fs['east'] = w
            if ea: fs['west'] = ea
        for fc, d in fs.items():
            d['uv'] = _uv(e['from'], e['to'], fc)
            if 'cullface' in d: d['cullface'] = fc
        out.append(e)
    return out


def tpl(name, elements, ao=True):
    if name in TPL: return name
    TPL[name] = elements
    return name


# ---------------------------------------------------------------- blocks
ROT_FACE = {'north': 0, 'east': 90, 'south': 180, 'west': 270}
ROT_STAIR = {'east': 0, 'south': 90, 'west': 180, 'north': 270}
DEFAULT_STATE = {'facing': 'north', 'v': 'single', 'h': 'single', 'on': 'false', 'powered': 'false', 'shape': 'straight',
                 'level': '0', 'rail': '0', 'north': 'false', 'east': 'false', 'south': 'false', 'west': 'false'}


def _match(cond, st):
    if not cond: return True
    for k, v in cond.items():
        if st.get(k) not in str(v).split('|'): return False
    return True


def title(i):
    return ' '.join(w.capitalize() for w in i.split('_')).replace('Dark Oak', 'Dark Oak')


def block(bid, tab, parts, tex, recipe=None, name=None, rotmode='face', boxes=None, item=None, **flags):
    """parts: list of (template, cond) ; tex: {var: texture}"""
    assert re.match(r'^[a-z0-9_]+$', bid), bid
    assert not any(b['id'] == bid for b in BLOCKS), 'dup ' + bid
    TABS.setdefault(tab, bid)
    st = dict(DEFAULT_STATE)
    if flags.get('onDefault'): st['on'] = 'true'
    tex = dict(tex)
    tex.setdefault('particle', tex.get('a') or list(tex.values())[0])
    # models + blockstate
    mp = []
    for idx, (tp, cond) in enumerate(parts):
        assert tp in TPL, tp
        mname = f'{bid}__{idx}'
        _write(f'models/block/{mname}.json', {'parent': f'{MOD}:block/tpl/{tp}', 'textures': tex})
        cond = dict(cond or {})
        if rotmode == 'none':
            mp.append({'when': cond, 'apply': {'model': f'{MOD}:{mname}'}} if cond else {'apply': {'model': f'{MOD}:{mname}'}})
        elif rotmode == 'face':
            for f, y in ROT_FACE.items():
                a = {'model': f'{MOD}:{mname}'}
                if y: a['y'] = y
                mp.append({'when': dict(cond, facing=f), 'apply': a})
        else:  # stairs / roof: high side east in model space
            shapes = cond.pop('shape', 'straight|inner_left|inner_right|outer_left|outer_right' if flags.get('roof') else None)
            for f, y in ROT_STAIR.items():
                if shapes is None:
                    a = {'model': f'{MOD}:{mname}'}
                    if y: a['y'] = y
                    mp.append({'when': dict(cond, facing=f), 'apply': a})
                    continue
                for sh in shapes.split('|'):
                    yy = (y + 270) % 360 if sh.endswith('left') else y
                    a = {'model': f'{MOD}:{mname}'}
                    if yy: a['y'] = yy
                    mp.append({'when': dict(cond, facing=f, shape=sh), 'apply': a})
    _write(f'blockstates/{bid}.json', {'multipart': mp})
    # item model: merge default-state parts
    els = []
    for tp, cond in (item or parts):
        c = dict(cond or {})
        if item or _match(c, st): els += TPL[tp]
    _write(f'models/item/{bid}.json', {'parent': 'block/block', 'textures': tex, 'elements': els})
    if boxes is None:
        boxes = {'d': [_bounds(els)]}
    d = {'id': bid, 'tab': tab, 'boxes': boxes}
    if rotmode == 'none': d['c4'] = flags.pop('c4', False)
    if rotmode == 'stairs': d['pf'] = 'player'
    d.update({k: v for k, v in flags.items() if v is not None and v is not False})
    BLOCKS.append(d)
    LANG[f'tile.{MOD}.{bid}.name'] = name or title(bid)
    if recipe: add_recipe(bid, *recipe)
    return bid


def _bounds(els):
    if not els: return [0, 0, 0, 16, 16, 16]
    lo = [min(max(0, e['from'][i]) for e in els) for i in range(3)]
    hi = [max(min(16, e['to'][i]) for e in els) for i in range(3)]
    for i in range(3):
        if hi[i] - lo[i] < 1: hi[i] = min(16, lo[i] + 1); lo[i] = hi[i] - 1
    return lo + hi


def pane(bid, tab, tex, edge, recipe=None, name=None):
    """vanilla-style pane blockstate with our textures"""
    TABS.setdefault(tab, bid)
    mods = {}
    for p in ['post', 'side', 'side_alt', 'noside', 'noside_alt']:
        mods[p] = f'{bid}__{p}'
        _write(f'models/block/{bid}__{p}.json', {'parent': f'minecraft:block/pane_{p}', 'textures': {'pane': tex, 'edge': edge}})
    mp = [{'apply': {'model': f'{MOD}:{mods["post"]}'}},
          {'when': {'north': 'true'}, 'apply': {'model': f'{MOD}:{mods["side"]}'}},
          {'when': {'east': 'true'}, 'apply': {'model': f'{MOD}:{mods["side"]}', 'y': 90}},
          {'when': {'south': 'true'}, 'apply': {'model': f'{MOD}:{mods["side_alt"]}'}},
          {'when': {'west': 'true'}, 'apply': {'model': f'{MOD}:{mods["side_alt"]}', 'y': 90}},
          {'when': {'north': 'false'}, 'apply': {'model': f'{MOD}:{mods["noside"]}'}},
          {'when': {'east': 'false'}, 'apply': {'model': f'{MOD}:{mods["noside_alt"]}'}},
          {'when': {'south': 'false'}, 'apply': {'model': f'{MOD}:{mods["noside_alt"]}', 'y': 90}},
          {'when': {'west': 'false'}, 'apply': {'model': f'{MOD}:{mods["noside"]}', 'y': 270}}]
    _write(f'blockstates/{bid}.json', {'multipart': mp})
    _write(f'models/item/{bid}.json', {'parent': 'item/generated', 'textures': {'layer0': tex}})
    BLOCKS.append({'id': bid, 'tab': tab, 'kind': 'pane'})
    LANG[f'tile.{MOD}.{bid}.name'] = name or title(bid)
    if recipe: add_recipe(bid, *recipe)


# ---------------------------------------------------------------- recipes
def add_recipe(result, pattern, key, count=1, shapeless=False):
    if shapeless:
        ings = key
        sig = ('S', tuple(sorted(json.dumps(i, sort_keys=True) for i in ings)))
        r = {'type': 'minecraft:crafting_shapeless', 'ingredients': ings, 'result': {'item': f'{MOD}:{result}', 'count': count}}
    else:
        used = set(''.join(pattern)) - {' '}
        key = {k: v for k, v in key.items() if k in used}
        pat = _shrink(pattern)
        norm = tuple('|'.join(json.dumps(key[c], sort_keys=True) if c != ' ' else '_' for c in row) for row in pat)
        mir = tuple('|'.join(json.dumps(key[c], sort_keys=True) if c != ' ' else '_' for c in row[::-1]) for row in pat)
        sig = ('P', min(norm, mir))
        r = {'type': 'minecraft:crafting_shaped', 'pattern': pattern, 'key': key, 'result': {'item': f'{MOD}:{result}', 'count': count}}
    if sig in SIGS:
        print('RECIPE CLASH', result, 'vs', SIGS[sig])
    SIGS[sig] = result
    RECIPES[result] = r


def _shrink(p):
    w = max(len(r) for r in p); p = [r.ljust(w) for r in p]
    p = [r for r in p if r.strip()]
    cols = [i for i in range(w) if any(r[i] != ' ' for r in p)]
    return [r[cols[0]:cols[-1] + 1] for r in p]


# ---------------------------------------------------------------- output
_FILES = {}


def _write(rel, obj):
    _FILES[rel] = obj


def flush(paintings):
    for d in ['blockstates', 'models', 'recipes', 'lang']:
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
    for name, els in TPL.items():
        _write(f'models/block/tpl/{name}.json', {'textures': {'particle': '#a'}, 'elements': els})
    for r, obj in RECIPES.items():
        _write(f'recipes/{r}.json', obj)
    for rel, obj in _FILES.items():
        p = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w') as fh: json.dump(obj, fh, separators=(',', ':'))
    tabs = {'roofs': None, 'windows': None, 'bridges': None, 'stairs': None, 'lights': None, 'furniture': None, 'holidays': None, 'paintings': None}
    for k in list(tabs):
        tabs[k] = TABS.get(k, 'painting')
    names = {'roofs': 'Roofs', 'windows': 'Windows', 'bridges': 'Bridges', 'stairs': 'Stairs & Balconies', 'lights': 'Lights & Lamps',
             'furniture': 'Furniture', 'holidays': 'Holidays', 'paintings': 'Paintings'}
    for k, v in names.items(): LANG[f'itemGroup.{MOD}.{k}'] = "Craftsman's " + v
    LANG[f'item.{MOD}.painting.name'] = 'Craftsman Painting'
    LANG['entity.craftsman.painting.name'] = 'Painting'
    with open(os.path.join(ROOT, 'cc_blocks.json'), 'w') as fh:
        json.dump({'tabs': tabs, 'blocks': BLOCKS, 'paintings': paintings}, fh, separators=(',', ':'))
    os.makedirs(os.path.join(ROOT, 'lang'), exist_ok=True)
    with open(os.path.join(ROOT, 'lang', 'en_us.lang'), 'w') as fh:
        for k in sorted(LANG): fh.write(f'{k}={LANG[k]}\n')
    # texture sanity: every own texture referenced must exist
    tdir = os.path.join(ROOT, 'textures', 'blocks')
    missing = set()
    for rel, obj in _FILES.items():
        for v in (obj.get('textures') or {}).values():
            if isinstance(v, str) and v.startswith(MOD + ':blocks/'):
                if not os.path.exists(os.path.join(tdir, v.split('/', 1)[1] + '.png')): missing.add(v)
    if missing: print('MISSING TEXTURES', sorted(missing)[:40], len(missing))
    print(f'{len(BLOCKS)} blocks, {len(TPL)} templates, {len(RECIPES)} recipes, {len(_FILES)} files')


def rot_y(els, times=1):
    """rotate elements 90 deg clockwise (seen from above) around the block centre, like blockstate y=90."""
    out = els
    for _ in range(times):
        nxt = []
        for e in out:
            f, t = e['from'], e['to']
            nf = [16 - t[2], f[1], f[0]]; nt = [16 - f[2], t[1], t[0]]
            m = {'north': 'east', 'east': 'south', 'south': 'west', 'west': 'north', 'up': 'up', 'down': 'down'}
            faces = {}
            for fc, d in e['faces'].items():
                d = dict(d); nfc = m[fc]
                d['uv'] = _uv(nf, nt, nfc)
                if 'cullface' in d: d['cullface'] = nfc
                faces[nfc] = d
            ne = {'from': nf, 'to': nt, 'faces': faces}
            if 'rotation' in e:
                r = dict(e['rotation']); o = r['origin']
                r['origin'] = [16 - o[2], o[1], o[0]]
                if r['axis'] == 'x': r['axis'] = 'z'
                elif r['axis'] == 'z': r['axis'] = 'x'; r['angle'] = -r['angle']
                ne['rotation'] = r
            if 'shade' in e: ne['shade'] = e['shade']
            nxt.append(ne)
        out = nxt
    return out


def stones(*names): return [s for s in names]


_VALID = {}


def _rows(cells):
    return [cells[0] + cells[1] + cells[2], cells[3] + 'C' + cells[4], cells[5] + cells[6] + cells[7]]


def _valid(two):
    if two not in _VALID:
        out, seen, base = [], set(), 3 if two else 2
        for n in range(1, base ** 8):
            cells, m = [], n
            for _ in range(8):
                cells.append((' AB' if two else ' A')[m % base]); m //= base
            if 'A' not in cells: continue
            rows = _rows(cells)
            key = min(tuple(_shrink(rows)), tuple(_shrink([r[::-1] for r in rows])))
            if key in seen: continue
            seen.add(key); out.append(rows)
            if len(out) > 600: break
        _VALID[two] = out
    return _VALID[two]


def coded(center_item, idx, a, b=None, count=1):
    """distinct 3x3 recipe #idx around a centre item (mirror-unique ring patterns of a / b / empty)."""
    rows = _valid(b is not None)[idx]
    key = {'C': center_item, 'A': a}
    if b is not None: key['B'] = b
    return (rows, key, count)
