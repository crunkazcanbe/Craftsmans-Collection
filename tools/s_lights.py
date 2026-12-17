"""Lights & lamps: stackable floor lamps / ceiling lights / street lamps / tiki torches (as tall as you build them),
paper lamps, garden lights, lanterns (+ wall), wall lamps, torches, candle holders, chandeliers, light slabs, ceiling fan
lights, lava lamp. Right click toggles, redstone switches the whole connected lamp."""
from core import *

TOP, BOT = {'v': 'single|neg'}, {'v': 'single|pos'}
MID_FULL, MID_SHORT = {'v': 'both|neg'}, {'v': 'single|pos'}
M, GLOW, FLAME = own('metal_frame'), own('lantern_glow'), own('flame')
LIT = dict(on='lit', onDefault=True)
NUG, TORCH, GP = I('iron_nugget'), I('torch'), I('glass_pane')
_n = [0]


def light(bid, parts, tex, light=15, rec=None, center=TORCH, **k):
    if rec is None:
        rec = coded(center, _n[0], NUG, GP); _n[0] += 1
    k.setdefault('hard', 0.5)
    k.setdefault('sound', 'metal')
    block(bid, 'lights', parts, tex, rec, light=light, **dict(LIT, **k))


# floor lamp (stackable)
tpl('lamp_base', [box(4, 0, 4, 12, 1.5, 12, 'm')])
tpl('lamp_pole', [box(7.5, 0, 7.5, 8.5, 16, 8.5, 'm')])
tpl('lamp_shade', [box(3, 8, 3, 13, 15, 13, 'c'), box(3.5, 7.9, 3.5, 12.5, 8.1, 12.5, 'l', shade=False), box(4, 15, 4, 12, 15.5, 12, 'm')])
# ceiling light (stackable downward)
tpl('cl_mount', [box(6, 15, 6, 10, 16, 10, 'm')])
tpl('cl_pole_full', [box(7.5, 0, 7.5, 8.5, 16, 8.5, 'm')])
tpl('cl_pole_short', [box(7.5, 7, 7.5, 8.5, 16, 8.5, 'm')])
tpl('cl_shade', [box(3, 2, 3, 13, 7, 13, 'c'), box(6.5, 1, 6.5, 9.5, 2, 9.5, 'l', shade=False)])
for c in COLORS:
    light(f'{c}_lamp', [('lamp_base', BOT), ('lamp_pole', None), ('lamp_shade', TOP)], {'m': M, 'c': wool(c), 'l': GLOW},
          rec=(['W', 'T', 'S'], {'W': I_wool(c), 'T': TORCH, 'S': I('stick')}, 1), v=True, sound='cloth', boxes={'d': [[3, 0, 3, 13, 16, 13]]})
    light(f'{c}_ceiling_light', [('cl_mount', TOP), ('cl_pole_full', MID_FULL), ('cl_pole_short', MID_SHORT), ('cl_shade', BOT)],
          {'m': M, 'c': wool(c), 'l': GLOW}, rec=(['N', 'T', 'W'], {'N': NUG, 'T': TORCH, 'W': I_wool(c)}, 1), v=True, sound='cloth',
          boxes={'d': [[3, 1, 3, 13, 16, 13]]})
    tpl('paper_lamp', [box(4, 1, 4, 12, 10, 12, 'p'), box(3.5, 0, 3.5, 12.5, 1, 12.5, 'w'), box(3.5, 10, 3.5, 12.5, 11, 12.5, 'w'),
                       box(7, 11, 7, 9, 13, 9, 'w')])
    light(f'{c}_paper_lamp', [('paper_lamp', None)], {'p': own(f'paper_{c}'), 'w': planks('dark_oak')}, 14,
          rec=(['PDP', 'PTP'], {'P': I('paper'), 'D': I_dye(c), 'T': TORCH}, 2), sound='cloth')

# tiki torches (stackable bamboo-style pole)
tpl('tiki_pole', [box(7, 0, 7, 9, 16, 9, 'a')])
tpl('tiki_head', [box(5.5, 11, 5.5, 10.5, 14, 10.5, 'a'), box(6, 10, 6, 10, 11, 10, 'b'), box(6.5, 14, 6.5, 9.5, 16.5, 9.5, 'f', shade=False)])
for w in WOODS:
    light(f'{w}_tiki_torch', [('tiki_pole', None), ('tiki_head', TOP)], {'a': log(w), 'b': mc('wool_colored_brown'), 'f': FLAME}, 14,
          rec=(['T', 'S', 'P'], {'T': TORCH, 'S': I('stick'), 'P': I_planks(w)}, 2), v=True, sound='wood', particle='flame',
          flames=[[8, 17, 8]], boxes={'d': [[5.5, 0, 5.5, 10.5, 16, 10.5]]})

# street lamps
tpl('sl_base', [box(5, 0, 5, 11, 3, 11, 'm'), box(6, 3, 6, 10, 5, 10, 'm')])
tpl('sl_pole', [box(7, 0, 7, 9, 16, 9, 'm')])
tpl('sl_head_classic', [box(4.5, 9, 4.5, 11.5, 10, 11.5, 'm'), box(5, 10, 5, 11, 15, 11, 'l', shade=False), box(4, 15, 4, 12, 16, 12, 'm'),
                        box(6, 16, 6, 10, 17, 10, 'm')] + [box(x, 10, z, x + 1, 15, z + 1, 'm') for x in (4.8, 10.2) for z in (4.8, 10.2)])
tpl('sl_head_double', [box(0, 14, 7, 16, 15, 9, 'm')] + [b for x in (1, 11) for b in (
    box(x, 8, 6, x + 4, 12, 10, 'l', shade=False), box(x - 0.5, 12, 5.5, x + 4.5, 13, 10.5, 'm'), box(x - 0.5, 7, 5.5, x + 4.5, 8, 10.5, 'm'),
    box(x + 1.5, 13, 7.5, x + 2.5, 14, 8.5, 'm'))])
for n, head in (('classic_street_lamp', 'sl_head_classic'), ('double_street_lamp', 'sl_head_double')):
    light(n, [('sl_base', BOT), ('sl_pole', None), (head, TOP)], {'m': M, 'l': GLOW}, v=True,
          rec=(['ITI', ' I ', ' I '] if 'classic' in n else ['TIT', ' I ', ' I '], {'I': I('iron_ingot'), 'T': TORCH}, 2),
          boxes={'d': [[4, 0, 4, 12, 16, 12]]})

# garden lights
GARDEN = {
    'garden_light': [box(6, 0, 6, 10, 8, 10, 'm'), box(6.5, 8, 6.5, 9.5, 11, 9.5, 'l', shade=False), box(5.5, 11, 5.5, 10.5, 12, 10.5, 'm')],
    'round_garden_light': [box(5, 0, 5, 11, 1, 11, 'm'), box(7, 1, 7, 9, 6, 9, 'm'), box(5, 6, 5, 11, 10, 11, 'l', shade=False), box(6, 10, 6, 10, 11, 10, 'l', shade=False)],
    'thin_garden_light': [box(7.5, 0, 7.5, 8.5, 12, 8.5, 'm'), box(7, 12, 7, 9, 15, 9, 'l', shade=False), box(6.5, 15, 6.5, 9.5, 15.5, 9.5, 'm')],
    'tower_garden_light': [box(5, 0, 5, 11, 13, 11, 's'), box(5.5, 7, 4.9, 10.5, 11, 11.1, 'l', shade=False), box(4.5, 13, 4.5, 11.5, 14, 11.5, 's'), box(6, 14, 6, 10, 16, 10, 's')],
    'striped_garden_light': [box(6, 0, 6, 10, 9, 10, 'm')] + [box(5.8, y, 5.8, 10.2, y + 1, 10.2, 'l', shade=False) for y in (2, 5)] + [box(5.5, 9, 5.5, 10.5, 12, 10.5, 'l', shade=False), box(5, 12, 5, 11, 13, 11, 'm')],
    'covered_garden_light': [box(7, 0, 7, 9, 8, 9, 'm'), box(6, 8, 6, 10, 12, 10, 'l', shade=False), box(4, 12, 4, 12, 13, 12, 'm'), box(5.5, 13, 5.5, 10.5, 14, 10.5, 'm')],
}
for n, els in GARDEN.items():
    tpl(n, els)
    light(n, [(n, None)], {'m': M, 'l': GLOW, 's': mc('stonebrick')}, 12, center=I('glowstone_dust'))

# lanterns (+ wall variants with a bracket)
def lantern(style):
    frame = [box(x, 1, z, x + 1, 8, z + 1, 'm') for x in (5, 10) for z in (5, 10)]
    body = [box(5, 0, 5, 11, 1, 11, 'm'), box(5.5, 1, 5.5, 10.5, 8, 10.5, 'l', shade=False), box(5, 8, 5, 11, 9, 11, 'm')]
    if style == 'chain': return body + frame + [box(7.5, 9, 7.5, 8.5, 16, 8.5, 'm')]
    if style == 'bell': return [box(4, 0, 4, 12, 1, 12, 'm'), box(5, 1, 5, 11, 7, 11, 'l', shade=False), box(4, 7, 4, 12, 8, 12, 'm'), box(5, 8, 5, 11, 9, 11, 'm'), box(6.5, 9, 6.5, 9.5, 11, 9.5, 'm')]
    if style == 'cross': return body + frame + [box(5.3, 4, 7.5, 10.7, 5, 8.5, 'm'), box(7.5, 4, 5.3, 8.5, 5, 10.7, 'm'), box(7, 9, 7, 9, 10, 9, 'm')]
    if style == 'covered': return body + frame + [box(4, 9, 4, 12, 10, 12, 'm'), box(5.5, 10, 5.5, 10.5, 11, 10.5, 'm'), box(7, 11, 7, 9, 12, 9, 'm')]
    if style == 'striped': return body + [box(5.4, y, 5.4, 10.6, y + 0.8, 10.6, 'm') for y in (2.5, 5)] + [box(7, 9, 7, 9, 10.5, 9, 'm')]
    if style == 'festive': return [box(5, 0, 5, 11, 1, 11, 'g'), box(5.5, 1, 5.5, 10.5, 8, 10.5, 'r', shade=False), box(5, 8, 5, 11, 9, 11, 'g'), box(7, 9, 7, 9, 10.5, 9, 'g')]
    if style == 'tavern': return [box(4.5, 0, 4.5, 11.5, 1.5, 11.5, 'w'), box(5.5, 1.5, 5.5, 10.5, 8, 10.5, 'l', shade=False), box(4.5, 8, 4.5, 11.5, 9.5, 11.5, 'w')] + [box(x, 1.5, z, x + 1, 8, z + 1, 'w') for x in (4.8, 10.2) for z in (4.8, 10.2)]


ARM = [box(7.5, 11, 8.5, 8.5, 12, 16, 'm'), box(7.5, 9, 7.5, 8.5, 12, 8.5, 'm'), box(6.5, 9, 15, 9.5, 14, 16, 'm')]
for i, st in enumerate(['chain', 'bell', 'cross', 'covered', 'striped', 'festive', 'tavern']):
    els = lantern(st)
    tpl(f'{st}_lantern', els)
    # wall variant: lift the lantern under the arm
    up = [dict(e, **{'from': [e['from'][0], e['from'][1] + 0, e['from'][2]], 'to': [e['to'][0], min(e['to'][1], 9), e['to'][2]]}) for e in els if e['from'][1] < 9]
    tpl(f'{st}_wall_lantern', [box(e['from'][0], e['from'][1], e['from'][2], e['to'][0], e['to'][1], e['to'][2], 'm' if '#m' in json.dumps(e) else
                                   ('l' if '#l' in json.dumps(e) else ('g' if '#g' in json.dumps(e) else ('r' if '#r' in json.dumps(e) else 'w'))),
                                   shade='#l' not in json.dumps(e) and '#r' not in json.dumps(e)) for e in up] + ARM)
    tex = {'m': M, 'l': GLOW, 'g': mc('gold_block'), 'r': own('lantern_red'), 'w': planks('dark_oak')}
    light(f'{st}_lantern', [(f'{st}_lantern', None)], tex)
    light(f'{st}_wall_lantern', [(f'{st}_wall_lantern', None)], tex, pf='wall', boxes={'d': [[5, 0, 5, 11, 14, 16]]})

tpl('wall_lamp', [box(6, 3, 15, 10, 13, 16, 'm'), box(7.5, 7, 11, 8.5, 8, 15, 'm'), box(5.5, 8, 7.5, 10.5, 13, 12.5, 'c'), box(6.5, 7, 8.5, 9.5, 8, 11.5, 'l', shade=False)])
tpl('square_wall_lamp', [box(4, 4, 15, 12, 12, 16, 'm'), box(5, 5, 13, 11, 11, 15, 'l', shade=False), box(4.5, 4.5, 12.5, 11.5, 5, 15, 'm'), box(4.5, 11, 12.5, 11.5, 11.5, 15, 'm')])
light('wall_lamp', [('wall_lamp', None)], {'m': M, 'l': GLOW, 'c': wool('white')}, pf='wall')
light('square_wall_lamp', [('square_wall_lamp', None)], {'m': M, 'l': GLOW}, pf='wall')

# torches
TORCHES = {
    'upgraded_torch': [box(7, 0, 7, 9, 10, 9, 'w'), box(6, 9, 6, 10, 11, 10, 'm'), box(7, 11, 7, 9, 14, 9, 'f', shade=False)],
    'rustic_torch': [box(7, 0, 7, 9, 9, 9, 'w'), box(6.5, 7, 6.5, 9.5, 11, 9.5, 'c'), box(7, 11, 7, 9, 14, 9, 'f', shade=False)],
    'framed_torch': [box(7, 0, 7, 9, 9, 9, 'w'), box(6, 9, 6, 10, 10, 10, 'w')] + [box(x, 10, z, x + 0.8, 14, z + 0.8, 'w') for x in (6, 9.2) for z in (6, 9.2)] + [box(7, 10, 7, 9, 13, 9, 'f', shade=False), box(6, 14, 6, 10, 15, 10, 'w')],
    'iron_framed_torch': [box(7, 0, 7, 9, 9, 9, 'm'), box(6, 9, 6, 10, 10, 10, 'm')] + [box(x, 10, z, x + 0.8, 14, z + 0.8, 'm') for x in (6, 9.2) for z in (6, 9.2)] + [box(7, 10, 7, 9, 13, 9, 'f', shade=False), box(6, 14, 6, 10, 15, 10, 'm')],
    'reinforced_torch': [box(7, 0, 7, 9, 10, 9, 'w'), box(6.8, 2, 6.8, 9.2, 3, 9.2, 'm'), box(6.8, 6, 6.8, 9.2, 7, 9.2, 'm'), box(6.5, 9, 6.5, 9.5, 11, 9.5, 'm'), box(7, 11, 7, 9, 14, 9, 'f', shade=False)],
}
for n, els in TORCHES.items():
    tpl(n, els)
    top = max(e['to'][1] for e in els if '#f' in json.dumps(e))
    light(n, [(n, None)], {'w': planks('spruce'), 'm': M, 'f': FLAME, 'c': wool('brown')}, 14, center=I('stick'), particle='flame',
          flames=[[8, top + 0.5, 8]], passable=True, sound='wood')

# candle holders + chandeliers
def candle(x, z, y0, h=5):
    return [box(x - 1, y0, z - 1, x + 1, y0 + h, z + 1, 'k'), box(x - 0.5, y0 + h, z - 0.5, x + 0.5, y0 + h + 1.5, z + 0.5, 'f', shade=False)]


def cup(x, z, y): return [box(x - 1.5, y - 1, z - 1.5, x + 1.5, y, z + 1.5, 'm')]


CANDLES = {
    'candle_holder': ([box(6, 0, 6, 10, 1, 10, 'm'), box(7.5, 1, 7.5, 8.5, 4, 8.5, 'm')] + cup(8, 8, 5) + candle(8, 8, 5), [(8, 5 + 6.5, 8)]),
    'double_candle_holder': ([box(6, 0, 6, 10, 1, 10, 'm'), box(7.5, 1, 7.5, 8.5, 5, 8.5, 'm'), box(4, 5, 7.5, 12, 6, 8.5, 'm')] + cup(4.5, 8, 7) + cup(11.5, 8, 7) + candle(4.5, 8, 7) + candle(11.5, 8, 7), [(4.5, 13.5, 8), (11.5, 13.5, 8)]),
    'triple_candle_holder': ([box(6, 0, 6, 10, 1, 10, 'm'), box(7.5, 1, 7.5, 8.5, 6, 8.5, 'm'), box(3, 5, 7.5, 13, 6, 8.5, 'm')] + cup(3.5, 8, 7) + cup(12.5, 8, 7) + cup(8, 8, 7) + candle(3.5, 8, 7, 4) + candle(12.5, 8, 7, 4) + candle(8, 8, 7, 6), [(3.5, 12.5, 8), (12.5, 12.5, 8), (8, 14.5, 8)]),
    'low_candle_holder': ([box(5, 0, 5, 11, 1, 11, 'm')] + candle(8, 8, 1, 3), [(8, 5.5, 8)]),
    'wall_candle_holder': ([box(6.5, 3, 15, 9.5, 9, 16, 'm'), box(7.5, 5, 9, 8.5, 6, 15, 'm')] + cup(8, 8.5, 7) + candle(8, 8.5, 7), [(8, 13.5, 8.5)]),
}
for metal, mt, mi in (('iron', M, I('iron_nugget')), ('golden', mc('gold_block'), I('gold_nugget'))):
    for n, (els, fl) in CANDLES.items():
        tpl(n, els)
        light(f'{metal}_{n}', [(n, None)], {'m': mt, 'k': own('candle'), 'f': FLAME}, 12, center=mi, particle='flame',
              flames=[list(f) for f in fl], passable=True, pf='wall' if 'wall' in n else 'face',
              rec=coded(mi, 50 + list(CANDLES).index(n), I('string'), I('honeycomb') if False else None))
    ring = lambda r, y: [box(8 - r, y, 8 - r, 8 + r, y + 1, 8 - r + 1, 'm'), box(8 - r, y, 8 + r - 1, 8 + r, y + 1, 8 + r, 'm'),
                         box(8 - r, y, 8 - r + 1, 8 - r + 1, y + 1, 8 + r - 1, 'm'), box(8 + r - 1, y, 8 - r + 1, 8 + r, y + 1, 8 + r - 1, 'm')]
    big = ring(7, 4) + [box(7.5, 5, 7.5, 8.5, 16, 8.5, 'm'), box(6.5, 3, 6.5, 9.5, 6, 9.5, 'm')] + [x for (cx, cz) in ((1.5, 1.5), (14.5, 1.5), (1.5, 14.5), (14.5, 14.5), (8, 1.5), (8, 14.5), (1.5, 8), (14.5, 8)) for x in candle(cx, cz, 5, 3)]
    small = ring(4, 5) + [box(7.5, 6, 7.5, 8.5, 16, 8.5, 'm')] + [x for (cx, cz) in ((4.5, 8), (11.5, 8), (8, 4.5), (8, 11.5)) for x in candle(cx, cz, 6, 3)]
    tpl('chandelier', big); tpl('small_chandelier', small)
    light(f'{metal}_chandelier', [('chandelier', None)], {'m': mt, 'k': own('candle'), 'f': FLAME}, 15, particle='flame',
          flames=[[cx, 9.8, cz] for (cx, cz) in ((1.5, 1.5), (14.5, 1.5), (1.5, 14.5), (14.5, 14.5), (8, 1.5), (8, 14.5), (1.5, 8), (14.5, 8))],
          rec=(['NNN', 'CIC'], {'N': mi, 'C': I('torch'), 'I': I('iron_ingot') if metal == 'iron' else I('gold_ingot')}, 1), passable=True)
    light(f'{metal}_small_chandelier', [('small_chandelier', None)], {'m': mt, 'k': own('candle'), 'f': FLAME}, 14, particle='flame',
          flames=[[cx, 10.8, cz] for (cx, cz) in ((4.5, 8), (11.5, 8), (8, 4.5), (8, 11.5))],
          rec=([' N ', 'CIC'], {'N': mi, 'C': I('torch'), 'I': I('iron_ingot') if metal == 'iron' else I('gold_ingot')}, 1), passable=True)

# light slabs
tpl('light_slab', [box(0, 0, 0, 16, 8, 16, 'a')])
tpl('light_slab_off', [box(0, 0, 0, 16, 8, 16, 'b')])
for n, t, ing in (('glowstone_slab', mc('glowstone'), I('glowstone')), ('sea_lantern_slab', mc('sea_lantern'), I('sea_lantern'))):
    block(n, 'lights', [('light_slab', None)], {'a': t}, (['MMM'], {'M': ing}, 6), rotmode='none', light=15, sound='glass', hard=0.3,
          boxes={'d': [[0, 0, 0, 16, 8, 16]]})
block('redstone_lamp_slab', 'lights', [('light_slab', {'on': 'true'}), ('light_slab_off', {'on': 'false'})],
      {'a': mc('redstone_lamp_on'), 'b': mc('redstone_lamp_off')}, (['MMM'], {'M': I('redstone_lamp')}, 6), rotmode='none', light=15,
      on='lit', sound='glass', hard=0.3, boxes={'d': [[0, 0, 0, 16, 8, 16]]})

# ceiling fan lights (wood blades)
blade = [box(9, 12, 6.5, 16, 12.6, 9.5, 'a')]
tpl('ceiling_fan', [box(7, 14, 7, 9, 16, 9, 'm'), box(6, 11, 6, 10, 14, 10, 'm'), box(6.5, 10, 6.5, 9.5, 11, 9.5, 'l', shade=False)]
    + blade + rot_y(blade, 1) + rot_y(blade, 2) + rot_y(blade, 3))
for w in WOODS:
    light(f'{w}_ceiling_fan_light', [('ceiling_fan', None)], {'a': planks(w), 'm': M, 'l': GLOW}, 15,
          rec=(['PIP', ' T '], {'P': I_slab(w), 'I': I('iron_ingot'), 'T': TORCH}, 1), passable=True)

tpl('lava_lamp', [box(6, 0, 6, 10, 3, 10, 'm'), box(6.5, 3, 6.5, 9.5, 12, 9.5, 'g'), box(7, 4, 7, 9, 7, 9, 'v', shade=False),
                  box(7.3, 8.5, 7.3, 8.7, 10.5, 8.7, 'v', shade=False), box(6.5, 12, 6.5, 9.5, 13.5, 9.5, 'm')])
light('lava_lamp', [('lava_lamp', None)], {'m': M, 'g': own('window_glass'), 'v': mc('lava_still')}, 10,
      rec=(['G', 'L', 'I'], {'G': GP, 'L': I('lava_bucket'), 'I': I('iron_ingot')}, 1), layer='cutout')
