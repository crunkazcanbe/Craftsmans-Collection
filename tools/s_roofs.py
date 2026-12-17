"""Roofs: 7 slope shapes with corner joins, awnings, rain gutters."""
from core import *

N = 8  # slices of 2 px -> shingle-like steps
PROFILES = {  # h(d), d = 0 (low eave, west) .. 16 (high side, east); thickness of the shell (None = solid attic)
    'roof': (lambda d: d, 4),
    'attic_roof': (lambda d: d, None),
    'steep_roof': (lambda d: 2 * d, 6),
    'upper_steep_roof': (lambda d: 2 * d - 16, 6),
    'lower_roof': (lambda d: d / 2, 3),
    'upper_lower_roof': (lambda d: 8 + d / 2, 3),
}


def _tops(h):
    return [max(0, min(16, h(2 * i + 2))) for i in range(N)]


def _layer(top, thick):
    if top <= 0: return None
    lo = 0 if thick is None else max(0, top - thick)
    return lo, top


def roof_shape(prof, shape):
    """our own stepped roof geometry. shape: straight / outer / inner. down face uses #b (underside)."""
    h, thick = PROFILES[prof]
    tops = _tops(h)
    els = []
    for i, top in enumerate(tops):
        y = _layer(top, thick)
        if not y: continue
        a, b = 2 * i, 2 * i + 2
        if shape == 'straight':
            els.append(box(a, y[0], 0, b, y[1], 16, down='b'))
        elif shape == 'outer':   # height = min(hx, hz): L at index i
            els.append(box(a, y[0], a, b, y[1], 16, down='b'))
            if b < 16: els.append(box(b, y[0], a, 16, y[1], b, down='b'))
        else:                    # inner: height = max(hx, hz)
            els.append(box(a, y[0], 0, b, y[1], b, down='b'))
            if a > 0: els.append(box(0, y[0], a, a, y[1], b, down='b'))
    return els


def roof_boxes(prof):
    h, thick = PROFILES[prof]
    out = {}
    for shape in ['straight', 'outer', 'inner']:
        bx = []
        for i in range(4):
            top = max(0, min(16, h(4 * i + 4)))
            if top <= 0: continue
            lo = 0 if thick is None else max(0, top - thick - 2)
            a, b = 4 * i, 4 * i + 4
            if shape == 'straight': bx.append([a, lo, 0, b, top, 16])
            elif shape == 'outer':
                bx.append([a, lo, a, b, top, 16])
                if b < 16: bx.append([b, lo, a, 16, top, b])
            else:
                bx.append([a, lo, 0, b, top, b])
                if a > 0: bx.append([0, lo, a, a, top, b])
        out[shape] = bx
    return out


def top_roof():
    els = []
    for i in range(N):
        top = 9 - abs(2 * i + 1 - 8)
        els.append(box(2 * i, max(0, top - 4), 0, 2 * i + 2, top, 16, down='b'))
    return els


for prof in PROFILES:
    for sh in ['straight', 'outer', 'inner']:
        tpl(f'{prof}_{sh}', roof_shape(prof, sh))
tpl('top_roof', top_roof())

SHAPES = list(PROFILES) + ['top_roof']
# recipe shapes per roof shape (M = material, X = shape marker)
PAT = {
    'roof': ['X  ', 'MM ', 'MMM'],
    'attic_roof': ['M  ', 'MM ', 'MMX'],
    'steep_roof': ['MX ', 'M  ', 'MM '],
    'upper_steep_roof': ['M  ', 'MX ', 'MM '],
    'lower_roof': ['X  ', 'MMM'],
    'upper_lower_roof': ['MMX', 'MMM'],
    'top_roof': [' X ', 'M M'],
}


def roof_family(prefix, a, b, ing, marker, sound='wood', hard=1.5, layer='cutout'):
    for s in SHAPES:
        bid = f'{prefix}_{s}'
        rec = (PAT[s], {'M': ing, 'X': marker}, 6 if s != 'top_roof' else 3)
        if s == 'top_roof':
            block(bid, 'roofs', [('top_roof', None)], {'a': a, 'b': b}, rec, rotmode='stairs', sound=sound, hard=hard,
                  boxes={'d': [[0, 0, 0, 16, 8, 16]]}, layer=layer)
        else:
            parts = [(f'{s}_straight', {'shape': 'straight'}), (f'{s}_outer', {'shape': 'outer_left|outer_right'}),
                     (f'{s}_inner', {'shape': 'inner_left|inner_right'})]
            block(bid, 'roofs', parts, {'a': a, 'b': b}, rec, rotmode='stairs', roof=True, sound=sound, hard=hard,
                  boxes=roof_boxes(s), layer=layer)


STICK = I('stick')
for w in WOODS:
    roof_family(f'{w}_shingle', own(f'shingles_{w}'), planks(w), I_slab(w), STICK)          # own shingle art
    roof_family(f'{w}_planks', planks(w), planks(w), I_planks(w), STICK)
for s in STONES:
    roof_family(f'{s}', stone(s), stone(s), I_stone(s), I('flint'), sound='stone', hard=2)
for c in COLORS:
    roof_family(f'{c}_terracotta', mc('hardened_clay_stained_' + CTEX[c]), mc('hardened_clay_stained_' + CTEX[c]), I_terra(c), I('flint'), sound='stone', hard=1.25)
    roof_family(f'{c}_concrete', concrete(c), concrete(c), I_concrete(c), I('flint'), sound='stone', hard=1.8)
    roof_family(f'{c}_tile', own(f'rooftile_{c}'), mc('hardened_clay'), I_terra(c), I('brick'), sound='stone', hard=1.5)
roof_family('terracotta', mc('hardened_clay'), mc('hardened_clay'), I('hardened_clay'), I('flint'), sound='stone', hard=1.25)
roof_family('thatch', own('thatch'), mc('hay_block_side'), I('wheat'), I('string'), sound='plant', hard=0.5)
roof_family('glass', own('roof_glass'), own('roof_glass'), I('glass_pane'), I('iron_nugget'), sound='glass', hard=0.3)

# ---------------------------------------------------------------- awnings (striped cloth slope, joins corners like roofs)
PROFILES['awning'] = (lambda d: 6 + d * 0.625, 2)
for sh in ['straight', 'outer', 'inner']:
    els = roof_shape('awning', sh)
    if sh == 'straight': els.append(box(0, 2, 0, 1, 7, 16, 'a'))   # front valance
    tpl(f'awning_{sh}', els)
for c in COLORS:
    if c == 'white': continue
    parts = [('awning_straight', {'shape': 'straight'}), ('awning_outer', {'shape': 'outer_left|outer_right'}),
             ('awning_inner', {'shape': 'inner_left|inner_right'})]
    block(f'{c}_striped_awning', 'roofs', parts, {'a': own(f'awning_{c}'), 'b': own(f'awning_{c}')},
          (['WSW', 'S S'], {'W': I_wool(c), 'S': I('stick')}, 4), rotmode='stairs', roof=True, sound='cloth', hard=0.5,
          boxes=roof_boxes('awning'), passable=False)

# ---------------------------------------------------------------- rain gutters (fill when it rains; bottles / buckets)
tpl('gutter_trough', [box(0, 10, 0, 16, 11, 7, 'a'), box(0, 11, 0, 16, 15, 1, 'a'), box(0, 11, 6, 16, 16, 7, 'a'),
                      box(1, 7, 7, 2, 12, 16, 'a'), box(14, 7, 7, 15, 12, 16, 'a')])
tpl('gutter_cap_w', [box(0, 11, 1, 1, 15, 6, 'a')])
tpl('gutter_cap_e', [box(15, 11, 1, 16, 15, 6, 'a')])
tpl('gutter_spout', [box(6, 0, 2, 10, 10, 6, 'a')])
for lv in (1, 2, 3):
    tpl(f'gutter_water{lv}', [box(0, 11, 1, 16, 11 + lv, 6, 'w', only=['up'], shade=False)])
for c in [None] + COLORS:
    bid = 'rain_gutter' if c is None else f'{c}_rain_gutter'
    t = mc('iron_block') if c is None else concrete(c)
    parts = [('gutter_trough', None), ('gutter_cap_w', {'h': 'single|pos'}), ('gutter_cap_e', {'h': 'single|neg'}),
             ('gutter_spout', {'h': 'single'}),
             ('gutter_water1', {'level': '1'}), ('gutter_water2', {'level': '2'}), ('gutter_water3', {'level': '3'})]
    rec = (['I I', 'INI'], {'I': I('iron_ingot'), 'N': I('iron_nugget')}, 6) if c is None else (['GD'], {'G': I('craftsman:rain_gutter'), 'D': I_dye(c)}, 1)
    block(bid, 'roofs', parts, {'a': t, 'w': mc('water_still')}, rec, h='x', gutter=True, sound='metal', hard=1.5, pf='wall',
          boxes={'d': [[0, 10, 0, 16, 16, 7]]})
