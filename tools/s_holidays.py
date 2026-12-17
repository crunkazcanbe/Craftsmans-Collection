"""Holidays: Christmas (trees that grow as you stack them, presents that hold items, ornaments, string lights, garlands,
wreaths, stockings, bells that ring, candy canes, snowmen, icicles, sleds, wood piles, doormats, balloons, mistletoe)
and Halloween / autumn (carved pumpkins that light up, gravestones, crosses, cobwebs that slow you, ghosts, skeletons,
scarecrow, hay bales, wheelbarrows, witch hat + bubbling cauldron, potions, garden tools, bats, wall decorations, autumn leaves)."""
from core import *

_c = {}


def H(center, a, b=None, count=1):
    k = json.dumps(center, sort_keys=True)
    _c[k] = _c.get(k, -1) + 1
    return coded(center, _c[k], a, b, count)


SNOW, PUMP = I('snowball'), I('pumpkin')


def hol(bid, parts, tex, rec, **k):
    k.setdefault('hard', 0.5)
    k.setdefault('sound', 'cloth')
    block(bid, 'holidays', parts, tex, rec, **k)


def logpiece(x0, y0, z0, x1, y1, z1):
    return [box(x0, y0, z0, x1, y1, z1, 'a', skip=['north', 'south']), box(x0, y0, z0, x1, y1, z1, 'b', only=['north', 'south'])]


# ---------------------------------------------------------------- christmas trees (stack them: wide bottom, narrow top, star)
def orn(els, y, r, tex='o'):
    return [box(8 - 0.75, y, 8 - r - 0.8, 8 + 0.75, y + 1.5, 8 - r, tex), box(8 + r, y + 1, 8 - 0.75, 8 + r + 0.8, y + 2.5, 8 + 0.75, 'p'),
            box(8 - 0.75, y + 0.5, 8 + r, 8 + 0.75, y + 2, 8 + r + 0.8, tex), box(8 - r - 0.8, y + 1.5, 8 - 0.75, 8 - r, y + 3, 8 + 0.75, 'p')]


LAYERS = {'single': [(3, 7, 6), (7, 11, 4), (11, 14, 2)], 'pos': [(3, 8, 7), (8, 12, 6), (12, 16, 5)],
          'both': [(0, 5, 6), (5, 10, 5), (10, 16, 4)], 'neg': [(0, 5, 4), (5, 9, 3), (9, 13, 2), (13, 15, 1)]}
for k, ls in LAYERS.items():
    els = [box(8 - r, y0, 8 - r, 8 + r, y1, 8 + r, 'n') for (y0, y1, r) in ls]
    tpl(f'tree_{k}', els)
    o = []
    for (y0, y1, r) in ls[:-1]: o += orn(o, y0 + 0.5, r)
    tpl(f'tree_orn_{k}', o)
tpl('tree_trunk', [box(6.5, 0, 6.5, 9.5, 3, 9.5, 'w')])
tpl('tree_star', [box(7.25, 14, 7.25, 8.75, 18, 8.75, 'g'), box(6, 15.5, 7.5, 10, 16.5, 8.5, 'g')])
tpl('tree_star_top', [box(7.25, 15, 7.25, 8.75, 19, 8.75, 'g'), box(6, 16.5, 7.5, 10, 17.5, 8.5, 'g')])
TREES = {'christmas_tree': (None, None), 'pine_tree': (None, None), 'snowy_pine_tree': (None, None),
         'red_decorated_christmas_tree': ('red', 'yellow'), 'blue_decorated_christmas_tree': ('blue', 'white'),
         'golden_decorated_christmas_tree': ('yellow', 'orange'), 'silver_decorated_christmas_tree': ('light_gray', 'white'),
         'colorful_decorated_christmas_tree': ('red', 'light_blue')}
for n, (o, p) in TREES.items():
    parts = [('tree_trunk', {'v': 'single|pos'})] + [(f'tree_{k}', {'v': k}) for k in LAYERS]
    tex = {'n': own('pine_snowy' if 'snowy' in n else 'pine'), 'w': log('spruce'), 'g': mc('gold_block')}
    if o:
        parts += [(f'tree_orn_{k}', {'v': k}) for k in LAYERS] + [('tree_star', {'v': 'single'}), ('tree_star_top', {'v': 'neg'})]
        tex.update(o=concrete(o), p=concrete(p))
    elif n == 'christmas_tree':
        parts += [('tree_star', {'v': 'single'}), ('tree_star_top', {'v': 'neg'})]
    hol(n, parts, tex, H(I('sapling', 1), I('leaves', 1), I_dye(o) if o else I('stick'), 2), v=True, sound='plant',
        boxes={'d': [[1, 0, 1, 15, 16, 15]]})

# ---------------------------------------------------------------- presents (hold items)
PCOL = ['red', 'green', 'blue', 'yellow', 'purple', 'cyan', 'magenta', 'white']
tpl('present', [box(3, 0, 3, 13, 8, 13, 'p'), box(6, 8, 7.5, 10, 10, 8.5, 'r'), box(7.5, 8, 6, 8.5, 10, 10, 'r')])
tpl('big_present', [box(1, 0, 1, 15, 13, 15, 'p'), box(5, 13, 7.5, 11, 16, 8.5, 'r'), box(7.5, 13, 5, 8.5, 16, 11, 'r')])
tpl('couple_presents', [box(1, 0, 2, 9, 7, 10, 'p'), box(9.5, 0, 6, 15, 5, 13, 'q'), box(4, 7, 5.5, 6, 8.5, 6.5, 'r'), box(11.8, 5, 9, 12.8, 6.5, 10, 'r')])
for i, c in enumerate(PCOL):
    tex = {'p': own(f'present_{c}'), 'q': own(f'present_{PCOL[(i + 3) % 8]}'), 'r': wool('red' if c != 'red' else 'yellow')}
    hol(f'{c}_present', [('present', None)], tex, H(I('paper'), I_dye(c), I('string')), store=9)
    hol(f'big_{c}_present', [('big_present', None)], tex, H(I('chest'), I_dye(c), I('paper')), store=27)
    hol(f'couple_{c}_presents', [('couple_presents', None)], tex, H(I('paper'), I_dye(c), I('chest')), store=18)

# ---------------------------------------------------------------- ornaments, lights, garlands, wreath, stockings, bells
tpl('ornament', [box(5, 3, 5, 11, 9, 11, 'o'), box(6, 2, 6, 10, 10, 10, 'o'), box(7, 9, 7, 9, 10.5, 9, 'g'), box(7.8, 10.5, 7.8, 8.2, 16, 8.2, 'g')])
for c in PCOL:
    hol(f'{c}_ornament', [('ornament', None)], {'o': concrete(c), 'g': mc('gold_block')}, H(I('glass_pane'), I_dye(c), I('gold_nugget'), 2),
        passable=True, sound='glass')
LIGHTSETS = {'colorful': ['red', 'yellow', 'blue', 'lime'], 'red': ['red'] * 4, 'yellow': ['yellow'] * 4, 'blue': ['light_blue'] * 4,
             'green': ['lime'] * 4, 'white': ['white'] * 4}
for n, cols in LIGHTSETS.items():
    bulbs = [box(x - 0.75, y, 14.2, x + 0.75, y + 2, 15.7, f'l{i}', shade=False) for i, (x, y) in enumerate(((2, 11), (6, 9.5), (10, 11), (14, 9.5)))]
    tpl(f'string_lights_{n}', [box(0, 13, 15, 16, 13.5, 15.5, 'k'), box(4, 11.5, 15, 8, 12, 15.5, 'k')] + bulbs)
    tex = {'k': wool('black'), **{f'l{i}': concrete(c) for i, c in enumerate(cols)}, 'particle': concrete(cols[0])}
    hol(f'{n}_string_lights', [(f'string_lights_{n}', None)], tex, H(I('glowstone_dust'), I('string'), I_dye(cols[0] if n != 'blue' else 'light_blue'), 4),
        pf='wall', h='x', on='lit', onDefault=True, light=8, passable=True, boxes={'d': [[0, 9, 14, 16, 14, 16]]})
tpl('garland', [box(0, 10, 13, 16, 14, 16, 'n'), box(3, 8, 13.5, 13, 10, 16, 'n'), box(6, 6.5, 14, 10, 8, 16, 'n')])
hol('garland', [('garland', None)], {'n': own('pine')}, H(I('leaves', 1), I('string'), None, 4), pf='wall', h='x', passable=True, sound='plant')
for n, cols in LIGHTSETS.items():
    bulbs = [box(x - 0.75, y, 12.6, x + 0.75, y + 1.5, 13.4, f'l{i}', shade=False) for i, (x, y) in enumerate(((2, 11), (6, 8.5), (10, 7), (14, 11)))]
    tpl(f'garland_lights_{n}', TPL['garland'] + bulbs)
    tex = {'n': own('pine'), **{f'l{i}': concrete(c) for i, c in enumerate(cols)}}
    hol(f'{n}_lights_garland', [(f'garland_lights_{n}', None)], tex, H(I('craftsman:garland'), I('glowstone_dust'), I_dye(cols[0]), 1),
        pf='wall', h='x', on='lit', onDefault=True, light=8, passable=True, sound='plant')
tpl('wreath', [box(3, 3, 14, 13, 5, 16, 'n'), box(3, 11, 14, 13, 13, 16, 'n'), box(3, 5, 14, 5, 11, 16, 'n'), box(11, 5, 14, 13, 11, 16, 'n'),
               box(6.5, 1.5, 13.5, 9.5, 4, 14.5, 'r'), box(4, 8, 13.6, 5, 9, 14, 'o'), box(11, 6, 13.6, 12, 7, 14, 'o'), box(8, 11.5, 13.6, 9, 12.5, 14, 'o')])
hol('wreath', [('wreath', None)], {'n': own('pine'), 'r': wool('red'), 'o': concrete('red')}, H(I('leaves', 1), I('stick'), I_dye('red')),
    pf='wall', passable=True, sound='plant')
tpl('stocking', [box(5, 4, 14, 10, 12, 16, 'c'), box(5, 1.5, 14, 13, 5, 16, 'c'), box(4.5, 11, 13.7, 10.5, 14, 16, 'w'), box(11, 1.5, 13.8, 13, 4, 16.0, 'w')])
for c in ['red', 'green', 'blue', 'white', 'purple']:
    hol(f'{c}_stocking', [('stocking', None)], {'c': wool(c), 'w': wool('white' if c != 'white' else 'red')}, H(I_wool(c), I('string'), I('wool', 0)),
        pf='wall', store=9, passable=True)
tpl('single_bell', [box(5.5, 5, 5.5, 10.5, 6, 10.5, 'g'), box(6, 6, 6, 10, 10, 10, 'g'), box(7, 10, 7, 9, 11, 9, 'g'), box(7.5, 11, 7.5, 8.5, 16, 8.5, 'r'),
                    box(7.5, 4, 7.5, 8.5, 5, 8.5, 'g')])
tpl('couple_bells', [box(e['from'][0] - 3.5 + 7 * j, e['from'][1] - j * 1.5, e['from'][2], e['to'][0] - 3.5 + 7 * j, e['to'][1] - j * 1.5, e['to'][2],
                         'g' if '#g' in json.dumps(e) else 'r') for j in (0, 1) for e in TPL['single_bell']] + [box(4, 14, 7.5, 12, 15.5, 8.5, 'r')])
hol('single_bell', [('single_bell', None)], {'g': mc('gold_block'), 'r': wool('red')}, H(I('gold_ingot'), I('gold_nugget'), I('string')), bell=True, passable=True, sound='metal')
hol('couple_bells', [('couple_bells', None)], {'g': mc('gold_block'), 'r': wool('red')}, H(I('gold_ingot'), I('gold_nugget'), I('wool', 14)), bell=True, passable=True, sound='metal')

# ---------------------------------------------------------------- candy canes
tpl('candy_block', [box(0, 0, 0, 16, 16, 16, 'c')])
tpl('candy_slab', [box(0, 0, 0, 16, 8, 16, 'c')])
tpl('cstairs_straight', [box(0, 0, 0, 16, 8, 16, 'c'), box(8, 8, 0, 16, 16, 16, 'c')])
tpl('cstairs_outer', [box(0, 0, 0, 16, 8, 16, 'c'), box(8, 8, 8, 16, 16, 16, 'c')])
tpl('cstairs_inner', [box(0, 0, 0, 16, 8, 16, 'c'), box(8, 8, 0, 16, 16, 16, 'c'), box(0, 8, 8, 8, 16, 16, 'c')])
tpl('candy_slim', [box(7, 0, 7, 9, 12, 9, 'c'), box(7, 12, 7, 11, 14, 9, 'c'), box(10, 10, 7, 12, 14, 9, 'c'), box(10.5, 8, 7, 12, 10, 9, 'c')])
for c in ['red', 'green', 'blue', 'purple']:
    t = {'c': own(f'candy_{c}')}
    src = H(SNOW, I('sugar'), I_dye(c), 4)
    hol(f'{c}_candy_cane_block', [('candy_block', None)], t, src, rotmode='none', full=True, layer='solid', sound='stone', hard=1)
    hol(f'{c}_candy_cane_slab', [('candy_slab', None)], t, (['BBB'], {'B': I(f'craftsman:{c}_candy_cane_block')}, 6), rotmode='none', sound='stone',
        hard=1, boxes={'d': [[0, 0, 0, 16, 8, 16]]})
    hol(f'{c}_candy_cane_stairs', [('cstairs_straight', {'shape': 'straight'}), ('cstairs_outer', {'shape': 'outer_left|outer_right'}),
                                   ('cstairs_inner', {'shape': 'inner_left|inner_right'})], t,
        (['B  ', 'BB ', 'BBB'], {'B': I(f'craftsman:{c}_candy_cane_block')}, 4), rotmode='stairs', roof=True, sound='stone', hard=1,
        boxes={'straight': [[0, 0, 0, 16, 8, 16], [8, 8, 0, 16, 16, 16]], 'outer': [[0, 0, 0, 16, 8, 16], [8, 8, 8, 16, 16, 16]],
               'inner': [[0, 0, 0, 16, 8, 16], [8, 8, 0, 16, 16, 16], [0, 8, 8, 8, 16, 16]]})
    hol(f'{c}_candy_cane', [('candy_slim', None)], t, (['B', 'S'], {'B': I(f'craftsman:{c}_candy_cane_block'), 'S': I('stick')}, 4), passable=True)

# ---------------------------------------------------------------- snowmen, snow, icicles
SNOWMAN = [box(2, 0, 2, 14, 9, 14, 's'), box(4, 9, 4, 12, 16, 12, 's'), box(5, 16, 5, 11, 22, 11, 's'),
           box(6, 19, 4.6, 7, 20, 5, 'k'), box(9, 19, 4.6, 10, 20, 5, 'k'), box(7.5, 17.5, 3, 8.5, 18.5, 5, 'o'),
           box(7.5, 13, 3.6, 8.5, 14, 4, 'k'), box(7.5, 10.5, 3.6, 8.5, 11.5, 4, 'k'), box(4, 15, 4, 12, 16.5, 12, 'r'), box(9, 12, 3.5, 11, 15, 4, 'r')]
HATS = {'snowman': [], 'snowman_with_top_hat': [box(4.5, 22, 4.5, 11.5, 22.8, 11.5, 'k'), box(5.5, 22.8, 5.5, 10.5, 27, 10.5, 'k'), box(5.4, 23.5, 5.4, 10.6, 24.3, 10.6, 'r')],
        'snowman_with_santa_hat': [box(4.8, 22, 4.8, 11.2, 23.5, 11.2, 'w'), box(5.5, 23.5, 5.5, 10.5, 25.5, 10.5, 'r'), box(6.5, 25.5, 6.5, 9.5, 27, 9.5, 'r'), box(9, 26, 7, 11, 28, 9, 'w')],
        'snowman_with_ushanka': [box(4.6, 21, 4.6, 11.4, 25, 11.4, 'b'), box(4.2, 18, 6, 5, 22, 10, 'b'), box(11, 18, 6, 11.8, 22, 10, 'b')],
        'snowman_with_ear_muffs': [box(4.2, 19, 7, 5, 21, 9, 'r'), box(11, 19, 7, 11.8, 21, 9, 'r'), box(4.6, 21.5, 7.5, 11.4, 22.3, 8.5, 'k')],
        'snowman_with_pan': [box(4.5, 22, 4.5, 11.5, 23, 11.5, 'i'), box(7.5, 22, 11.5, 8.5, 22.8, 16, 'i')]}
for n, hat in HATS.items():
    tpl(n, SNOWMAN + hat)
    hol(n, [(n, None)], {'s': mc('snow'), 'k': mc('coal_block'), 'o': concrete('orange'), 'r': wool('red'), 'w': wool('white'),
                         'b': wool('brown'), 'i': own('metal_frame')}, H(I('snow'), I('coal', 0), I('carrot') if n == 'snowman' else I_wool('red')),
        sound='snow', boxes={'d': [[2, 0, 2, 14, 16, 14]]})
tpl('snow_layer', [box(0, 0, 0, 16, 2, 16, 's')])
hol('unmeltable_snow', [('snow_layer', None)], {'s': mc('snow')}, (['SIS'], {'S': I('snow'), 'I': I('ice')}, 6), rotmode='none', sound='snow',
    boxes={'d': [[0, 0, 0, 16, 2, 16]]})
ICICLES = {'icicle': [box(7, 10, 7, 9, 16, 9, 'i'), box(7.5, 5, 7.5, 8.5, 10, 8.5, 'i')],
           'thick_icicle': [box(5, 11, 5, 11, 16, 11, 'i'), box(6, 6, 6, 10, 11, 10, 'i'), box(7, 2, 7, 9, 6, 9, 'i')],
           'sharp_icicle': [box(7, 12, 7, 9, 16, 9, 'i'), box(7.5, 4, 7.5, 8.5, 12, 8.5, 'i'), box(7.75, 0, 7.75, 8.25, 4, 8.25, 'i')],
           'big_icicles': [box(1, 12, 1, 15, 16, 15, 'i'), box(2, 6, 2, 5, 12, 5, 'i'), box(9, 4, 4, 12, 12, 7, 'i'), box(5, 8, 10, 8, 12, 13, 'i'), box(12, 2, 11, 14, 12, 13, 'i')]}
for n, els in ICICLES.items():
    tpl(n, els)
    tip = min(e['from'][1] for e in els)
    hol(n, [(n, None)], {'i': mc('ice_packed')}, H(I('ice'), I('packed_ice'), None, 2), passable=True, sound='glass', particle='drip',
        flames=[[8, tip, 8]], layer='translucent')

# ---------------------------------------------------------------- sled, wood piles, doormats, balloons, mistletoe
tpl('sled', [box(2, 0, 1, 3, 1, 15, 'm'), box(13, 0, 1, 14, 1, 15, 'm'), box(2, 1, 2, 3, 3, 3, 'm'), box(13, 1, 2, 14, 3, 3, 'm'),
             box(2, 1, 13, 3, 3, 14, 'm'), box(13, 1, 13, 14, 3, 14, 'm'), box(1.5, 3, 1.5, 14.5, 4, 14.5, 'a'), box(2, 0, 0, 3, 3, 1, 'm'),
             box(13, 0, 0, 14, 3, 1, 'm'), box(2, 4, 14, 14, 8, 15, 'a')])
hol('wooden_sled', [('sled', None)], {'a': planks('spruce'), 'm': own('metal_frame')}, H(I('planks', 1), I('iron_ingot'), I('stick')), sound='wood')
pile = []
for (x, y) in ((0.5, 0), (5.5, 0), (10.5, 0), (3, 4.5), (8, 4.5), (5.5, 9)):
    pile += logpiece(x, y, 1, x + 5, y + 4.5, 15)
tpl('wood_pile', pile)
for w in ['oak', 'spruce', 'birch', 'jungle', 'acacia', 'dark_oak']:
    hol(f'pile_of_{w}_wood', [('wood_pile', None)], {'a': log(w), 'b': logtop(w)}, (['L L', 'LLL'], {'L': I_log(w)}, 1), sound='wood', hard=1.5)
tpl('doormat', [box(1, 0, 3, 15, 0.5, 13, 'd')])
for n in ['tree', 'sock', 'reindeer', 'present', 'pumpkin', 'ghost', 'bat', 'welcome']:
    hol(f'{n}_doormat', [('doormat', None)], {'d': own(f'doormat_{n}')}, H(I('carpet', 12), I('string'), I_dye({'tree': 'green', 'sock': 'red', 'reindeer': 'brown', 'present': 'blue',
        'pumpkin': 'orange', 'ghost': 'white', 'bat': 'black', 'welcome': 'yellow'}[n])), passable=True, boxes={'d': [[1, 0, 3, 15, 1, 13]]})
tpl('balloon', [box(5, 7, 5, 11, 14, 11, 'c'), box(5.5, 6, 5.5, 10.5, 15, 10.5, 'c'), box(4.5, 8, 4.5, 11.5, 13, 11.5, 'c'), box(7.5, 5, 7.5, 8.5, 6, 8.5, 'c'),
                box(7.9, 0, 7.9, 8.1, 5, 8.1, 'w')])
tpl('face_balloon', [box(5, 7, 5, 11, 14, 11, 'c', skip=['north']), box(5, 7, 5, 11, 14, 11, 'f', only=['north']), box(5.5, 6, 5.5, 10.5, 7, 10.5, 'c'),
                     box(5.5, 14, 5.5, 10.5, 15, 10.5, 'c'), box(7.5, 5, 7.5, 8.5, 6, 8.5, 'c'), box(7.9, 0, 7.9, 8.1, 5, 8.1, 'w')])
for c in ['red', 'blue', 'yellow', 'green', 'purple', 'pink']:
    hol(f'{c}_balloon', [('balloon', None)], {'c': concrete(c), 'w': wool('white')}, H(I('slime_ball'), I_dye(c), I('string'), 2), passable=True)
hol('golden_balloon', [('balloon', None)], {'c': mc('gold_block'), 'w': wool('white')}, H(I('slime_ball'), I('gold_nugget'), I('string'), 2), passable=True)
for n, (c, f, ing) in {'santa_balloon': (wool('red'), 'face_santa', I('wool', 14)), 'pumpkin_balloon': (mc('pumpkin_side'), 'face_pumpkin', I('pumpkin_seeds')),
                       'ghost_balloon': (wool('white'), 'face_ghost', I('bone')), 'skeleton_balloon': (mc('bone_block_side'), 'face_skeleton', I('dye', 15)),
                       'candy_cane_balloon': (own('candy_red'), 'face_candy', I('sugar'))}.items():
    hol(n, [('face_balloon', None)], {'c': c, 'f': own(f), 'w': wool('white')}, H(I('slime_ball'), ing, I('string'), 2), passable=True)
tpl('mistletoe', [box(5, 6, 5, 11, 11, 11, 'n'), box(6, 5, 7, 7, 6, 8, 'r'), box(9, 5, 8, 10, 6, 9, 'r'), box(7.9, 11, 7.9, 8.1, 16, 8.1, 'w')])
hol('mistletoe', [('mistletoe', None)], {'n': own('pine'), 'r': concrete('red'), 'w': wool('white')}, H(I('leaves', 0), I('string'), I_dye('red')), passable=True, sound='plant')

# ---------------------------------------------------------------- halloween: pumpkins
for face in ['smile', 'shocked', 'screaming', 'friendly', 'evil']:
    tpl(f'carved_{face}', [box(0, 0, 0, 16, 16, 16, 'a', up='b', down='b', skip=['north']), box(0, 0, 0, 16, 16, 16, 'f', only=['north'])])
    tpl(f'carved_{face}_lit', [box(0, 0, 0, 16, 16, 16, 'a', up='b', down='b', skip=['north']), box(0, 0, 0, 16, 16, 16, 'g', only=['north'], shade=False)])
    hol(f'carved_{face}_pumpkin', [(f'carved_{face}', {'on': 'false'}), (f'carved_{face}_lit', {'on': 'true'})],
        {'a': mc('pumpkin_side'), 'b': mc('pumpkin_top'), 'f': own(f'pumpkin_{face}'), 'g': own(f'pumpkin_{face}_lit')},
        (['P', 'T'] if face == 'smile' else ['P', 'D'], {'P': PUMP, 'T': I('flint'), 'D': I_dye({'shocked': 'white', 'screaming': 'black', 'friendly': 'yellow', 'evil': 'red'}.get(face, 'white'))}, 1),
        on='lit', light=15, sound='wood', hard=1, boxes={'d': [[0, 0, 0, 16, 16, 16]]})
PUMPKINS = {'small_pumpkin': [box(5, 0, 5, 11, 5, 11, 'a', up='b'), box(7.5, 5, 7.5, 8.5, 7, 8.5, 's')],
            'medium_pumpkin': [box(3, 0, 3, 13, 8, 13, 'a', up='b'), box(7.5, 8, 7.5, 8.5, 10, 8.5, 's')],
            'large_pumpkin': [box(1, 0, 1, 15, 13, 15, 'a', up='b'), box(7, 13, 7, 9, 16, 9, 's')],
            'pair_of_pumpkins': [box(1, 0, 2, 9, 7, 10, 'a', up='b'), box(4.5, 7, 5.5, 5.5, 9, 6.5, 's'), box(9.5, 0, 8, 14.5, 5, 13, 'a', up='b'), box(11.5, 5, 10, 12.5, 6.5, 11, 's')],
            'three_pumpkins': [box(1, 0, 1, 8, 6, 8, 'a', up='b'), box(9, 0, 2, 15, 5, 8, 'a', up='b'), box(4, 0, 9, 12, 8, 15, 'a', up='b'), box(7.5, 8, 11.5, 8.5, 10, 12.5, 's')]}
for n, els in PUMPKINS.items():
    tpl(n, els)
    hol(n, [(n, None)], {'a': mc('pumpkin_side'), 'b': mc('pumpkin_top'), 's': log('oak')}, H(PUMP, I('pumpkin_seeds'), None, 2), sound='wood')

# gravestones / crosses
GRAVES = {'gravestone': [box(3, 0, 6, 13, 12, 10), box(4, 12, 6, 12, 13.5, 10), box(5.5, 13.5, 6, 10.5, 14.5, 10), box(2, 0, 5, 14, 1.5, 11)],
          'tall_gravestone': [box(4, 0, 6, 12, 20, 10), box(5, 20, 6, 11, 21.5, 10), box(3, 0, 5, 13, 2, 11)],
          'square_gravestone': [box(2, 0, 6, 14, 12, 10), box(1.5, 0, 5, 14.5, 2, 11), box(1.5, 12, 5.5, 14.5, 13, 10.5)],
          'slanted_gravestone': [box(3, 0, 6, 13, 12, 10, rot={'origin': [8, 0, 8], 'axis': 'x', 'angle': -22.5}), box(2, 0, 4, 14, 1.5, 12)],
          'flat_gravestone': [box(2, 0, 1, 14, 2, 15), box(4, 2, 2, 12, 2.5, 6)],
          'small_gravestone': [box(5, 0, 7, 11, 7, 9), box(6, 7, 7, 10, 8, 9)],
          'stone_cross': [box(7, 0, 7, 9, 18, 9), box(3.5, 11, 7, 12.5, 13, 9), box(5, 0, 5, 11, 2, 11)],
          'wooden_cross': [box(7.25, 0, 7.25, 8.75, 17, 8.75, 'w'), box(4, 11, 7.25, 12, 12.5, 8.75, 'w')]}
for n, els in GRAVES.items():
    tpl(n, els)
    hol(n, [(n, None)], {'a': mc('stonebrick_mossy'), 'w': planks('spruce')}, H(I('stone', 0), I('cobblestone') if 'wood' not in n else I('stick'), I('bone'), 1),
        sound='wood' if 'wood' in n else 'stone', hard=1.5)

# cobwebs (slow you like webs)
for n in ['half', 'cornered', 'triangle', 'pyramid', 'hanging', 'spooky', 'chaotic', 'outlined']:
    tpl('web_cross', [box(0.8, 0, 8, 15.2, 16, 8, 'a', only=['north', 'south'], rot={'origin': [8, 8, 8], 'axis': 'y', 'angle': 45, 'rescale': True}),
                      box(8, 0, 0.8, 8, 16, 15.2, 'a', only=['west', 'east'], rot={'origin': [8, 8, 8], 'axis': 'y', 'angle': 45, 'rescale': True})])
    tpl('web_wall', [box(0, 0, 15.5, 16, 16, 15.5, 'a', only=['north', 'south'])])
    hol(f'{n}_cobweb', [('web_wall' if n in ('cornered', 'outlined', 'half') else 'web_cross', None)], {'a': own(f'web_{n}')},
        H(I('web'), I('string'), None, 2), web=True, pf='wall', sound='web', hard=1, boxes={'d': [[0, 0, 0, 16, 16, 16]]})

# ghosts, skeletons, scarecrow, hay, wheelbarrows, witch stuff, potions, tools, bats
GH = [box(4, 4, 4, 12, 14, 12, 'h', skip=['north']), box(4, 4, 4, 12, 14, 12, 'e', only=['north']), box(5, 14, 5, 11, 15, 11, 'h'),
      box(4, 2, 4, 6, 4, 6, 'h'), box(10, 2, 4, 12, 4, 6, 'h'), box(7, 1, 10, 9, 4, 12, 'h'), box(4, 3, 10, 6, 4, 12, 'h'), box(10, 2.5, 7, 12, 4, 9, 'h'),
      box(2.5, 8, 6, 4, 11, 9, 'h'), box(12, 8, 6, 13.5, 11, 9, 'h')]
for n in ['ghost', 'haunting_ghost', 'happy_ghost']:
    tpl(n, GH)
    hol(n, [(n, None)], {'h': own('ghost'), 'e': own(f'{n}_face')}, H(I('wool', 0), I('ghast_tear') if n == 'ghost' else I('string'), I('glowstone_dust') if n != 'ghost' else None),
        passable=True, light=6, layer='cutout')
BONE = {'sitting_skeleton': [box(6, 0, 9, 10, 6, 11), box(5.5, 6, 9, 10.5, 9, 13), box(6.5, 9, 9.5, 9.5, 12, 12.5, 'k', skip=['north']), box(6.5, 9, 9.5, 9.5, 12, 12.5, 'f', only=['north']),
                             box(4, 0, 3, 5.5, 1.5, 10, 'a'), box(10.5, 0, 3, 12, 1.5, 10, 'a'), box(4, 4, 7, 5, 7, 11, 'a'), box(11, 4, 7, 12, 7, 11, 'a'), box(7.5, 1, 9.5, 8.5, 6, 10.5, 'a')],
        'ground_skeleton': [box(4, 0, 2, 12, 1, 9), box(6, 0, 9, 10, 3, 13, 'k', skip=['up']), box(6, 0, 9, 10, 3, 13, 'f', only=['up']),
                            box(2, 0, 3, 3.5, 1, 11), box(12.5, 0, 3, 14, 1, 11), box(5, 0, -0.0, 6.5, 1, 2), box(9.5, 0, 0, 11, 1, 2)]}
for n, els in BONE.items():
    tpl(n, els)
    hol(n, [(n, None)], {'a': mc('bone_block_side'), 'k': mc('bone_block_top'), 'f': own('skull_face')}, H(I('bone'), I('bone'), I('skull', 0)), sound='stone', passable=True)
tpl('scarecrow', [box(7.25, 0, 7.25, 8.75, 24, 8.75, 'w'), box(1, 17, 7.25, 15, 18.5, 8.75, 'w'), box(5, 9, 6, 11, 19, 10, 'c'), box(2.5, 16, 6.5, 5, 19, 9.5, 'c'),
                  box(11, 16, 6.5, 13.5, 19, 9.5, 'c'), box(4.5, 19, 4.5, 11.5, 26, 11.5, 'p', skip=['north']), box(4.5, 19, 4.5, 11.5, 26, 11.5, 'f', only=['north']),
                  box(3.5, 26, 3.5, 12.5, 27, 12.5, 'h'), box(5.5, 27, 5.5, 10.5, 30, 10.5, 'h'), box(4, 7, 5.5, 12, 9, 10.5, 'y')])
hol('scarecrow', [('scarecrow', None)], {'w': planks('spruce'), 'c': wool('brown'), 'p': mc('pumpkin_side'), 'f': own('pumpkin_smile'), 'h': wool('black'),
                                         'y': mc('hay_block_side')}, H(PUMP, I('hay_block'), I('stick')), sound='wood', boxes={'d': [[4, 0, 4, 12, 16, 12]]})
tpl('standing_hay_bale', [box(4, 0, 3, 12, 14, 13, 'a', up='b', down='b'), box(3.8, 3, 2.8, 12.2, 4, 13.2, 'r'), box(3.8, 10, 2.8, 12.2, 11, 13.2, 'r')])
tpl('laying_hay_bale', [box(1, 0, 4, 15, 8, 12, 'a', up='a'), box(4, -0.0, 3.8, 5, 8.2, 12.2, 'r'), box(11, 0, 3.8, 12, 8.2, 12.2, 'r')])
for n in ['standing_hay_bale', 'laying_hay_bale']:
    hol(n, [(n, None)], {'a': mc('hay_block_side'), 'b': mc('hay_block_top'), 'r': wool('brown')}, H(I('wheat'), I('string'), I('wheat_seeds')), sound='plant')
WB = [box(3, 5, 2, 13, 6, 13, 'w'), box(3, 6, 2, 4, 10, 13, 'w'), box(12, 6, 2, 13, 10, 13, 'w'), box(4, 6, 2, 12, 10, 3, 'w'), box(4, 6, 12, 12, 10, 13, 'w'),
      box(7, 0, 0.5, 9, 4, 4.5, 'k'), box(7.5, 2, 2, 8.5, 5, 3, 'w'), box(4, 2, 11, 5, 5, 13, 'w'), box(11, 2, 11, 12, 5, 13, 'w'),
      box(4, 7, 13, 5, 8, 16, 'w'), box(11, 7, 13, 12, 8, 16, 'w')]
tpl('pumpkin_wheelbarrow', WB + [box(4, 6, 3, 12, 12, 12, 'c', up='t')])
tpl('hay_wheelbarrow', WB + [box(4, 6, 3, 12, 11, 12, 'c', up='t')])
hol('pumpkin_wheelbarrow', [('pumpkin_wheelbarrow', None)], {'w': planks('spruce'), 'k': wool('black'), 'c': mc('pumpkin_side'), 't': mc('pumpkin_top')}, H(PUMP, I('planks', 1), I('iron_ingot')), sound='wood')
hol('hay_wheelbarrow', [('hay_wheelbarrow', None)], {'w': planks('spruce'), 'k': wool('black'), 'c': mc('hay_block_side'), 't': mc('hay_block_top')}, H(I('hay_block'), I('planks', 1), I('iron_ingot')), sound='wood')
tpl('witch_hat', [box(2, 0, 2, 14, 1, 14, 'k'), box(4, 1, 4, 12, 4, 12, 'k'), box(3.8, 1, 3.8, 12.2, 2, 12.2, 'p'), box(5, 4, 5, 11, 7, 11, 'k'),
                  box(6, 7, 6.5, 10, 10, 10.5, 'k'), box(7, 10, 8, 9, 12, 10, 'k'), box(7.5, 11.5, 9.5, 8.5, 13, 11.5, 'k')])
hol('witch_hat', [('witch_hat', None)], {'k': wool('black'), 'p': wool('purple')}, H(I('wool', 15), I('string'), I_dye('purple')))
tpl('witch_cauldron', [box(1, 2, 1, 15, 14, 3, 'c'), box(1, 2, 13, 15, 14, 15, 'c'), box(1, 2, 3, 3, 14, 13, 'c'), box(13, 2, 3, 15, 14, 13, 'c'),
                       box(3, 2, 3, 13, 4, 13, 'c'), box(3, 11, 3, 13, 12, 13, 'l', shade=False), box(2, 0, 2, 4, 2, 4, 'c'), box(12, 0, 2, 14, 2, 4, 'c'),
                       box(2, 0, 12, 4, 2, 14, 'c'), box(12, 0, 12, 14, 2, 14, 'c')])
hol('witch_cauldron', [('witch_cauldron', None)], {'c': own('metal_frame'), 'l': own('brew')}, H(I('cauldron'), I('spider_eye'), I('nether_wart')),
    sound='metal', hard=2, particle='witch', flames=[[8, 12.5, 8]], light=4)
def potion(x, z, liq, h=4):
    return [box(x - 1.5, 0, z - 1.5, x + 1.5, h, z + 1.5, liq), box(x - 0.75, h, z - 0.75, x + 0.75, h + 2, z + 0.75, 'g'), box(x - 0.6, h + 2, z - 0.6, x + 0.6, h + 3, z + 0.6, 'w')]
tpl('single_potion', potion(8, 8, 'p'))
tpl('pair_of_potions', potion(5.5, 7, 'p') + potion(10.5, 9.5, 'q', 3))
tpl('three_potions', potion(4.5, 6, 'p') + potion(11, 6.5, 'q', 3) + potion(8, 11, 'r', 5))
for n in ['single_potion', 'pair_of_potions', 'three_potions']:
    hol(n, [(n, None)], {'p': concrete('purple'), 'q': concrete('lime'), 'r': concrete('red'), 'g': own('window_glass'), 'w': planks('oak')},
        H(I('glass_bottle'), I('nether_wart'), I('spider_eye') if n != 'single_potion' else None), sound='glass', passable=True)
lean = {'origin': [8, 0, 8], 'axis': 'z', 'angle': 22.5}
TOOLS = {'standing_shovel': [box(7.5, 4, 7.5, 8.5, 18, 8.5, 'w', rot=lean), box(6.5, 0, 7.5, 9.5, 4.5, 8.5, 'm', rot=lean)],
         'standing_rake': [box(7.5, 3, 7.5, 8.5, 19, 8.5, 'w', rot=lean), box(5, 2, 7.5, 11, 3, 8.5, 'm', rot=lean)] + [box(x, 0, 7.5, x + 0.6, 2, 8.5, 'm', rot=lean) for x in (5, 6.8, 8.6, 10.4)],
         'standing_broomstick': [box(7.5, 5, 7.5, 8.5, 20, 8.5, 'w', rot=lean), box(6, 0, 6, 10, 5, 10, 'h', rot=lean), box(6.5, 4.5, 6.5, 9.5, 5.5, 9.5, 'r', rot=lean)]}
for n, els in TOOLS.items():
    tpl(n, els)
    hol(n, [(n, None)], {'w': planks('spruce'), 'm': own('metal_frame'), 'h': mc('hay_block_side'), 'r': wool('red')},
        H(I('stick'), I('iron_ingot') if 'broom' not in n else I('wheat'), I('stick')), sound='wood', passable=True)
tpl('bat_sleeping', [box(6, 7, 7, 10, 13, 9, 'b'), box(5, 8, 7.5, 6, 13, 8.5, 'b'), box(10, 8, 7.5, 11, 13, 8.5, 'b'), box(6.5, 4.5, 7, 9.5, 7, 9, 'b'),
                     box(7, 13, 7.5, 7.5, 16, 8.5, 'b'), box(8.5, 13, 7.5, 9, 16, 8.5, 'b')])
tpl('bat_awake', [box(6.5, 4, 7, 9.5, 9, 9, 'b'), box(6.5, 9, 7, 9.5, 12, 9.5, 'b'), box(1, 6, 7.5, 6.5, 10, 8.5, 'b'), box(9.5, 6, 7.5, 15, 10, 8.5, 'b'),
                  box(6.5, 12, 7.5, 7.5, 13.5, 8.5, 'b'), box(8.5, 12, 7.5, 9.5, 13.5, 8.5, 'b'), box(7, 10, 6.9, 7.6, 10.6, 7, 'e'), box(8.4, 10, 6.9, 9, 10.6, 7, 'e')])
for n in ['bat_sleeping', 'bat_awake']:
    hol(n, [(n, None)], {'b': wool('brown'), 'e': concrete('red')}, H(I('leather'), I('string'), I('wool', 12) if 'sleep' in n else I('spider_eye')), passable=True)

# wall decorations (flat, cut-out pictures) + autumn leaves
tpl('wall_deco', [box(0, 0, 15.5, 16, 16, 15.6, 'd', only=['north', 'south'])])
DECOS = ['star', 'stars', 'santa_hat', 'present', 'stocking', 'ornament', 'bell', 'candy_cane', 'snowflake', 'ghost', 'bat', 'pumpkin', 'spider', 'witch_hat', 'cat']
for n in DECOS:
    hol(f'{n}_wall_deco', [('wall_deco', None)], {'d': own(f'deco_{n}')}, H(I('paper'), I('stick'), I_dye({'star': 'yellow', 'stars': 'yellow', 'santa_hat': 'red', 'present': 'blue',
        'stocking': 'red', 'ornament': 'magenta', 'bell': 'orange', 'candy_cane': 'pink', 'snowflake': 'light_blue', 'ghost': 'white', 'bat': 'black', 'pumpkin': 'orange',
        'spider': 'gray', 'witch_hat': 'purple', 'cat': 'black'}[n])), pf='wall', passable=True, boxes={'d': [[0, 0, 15, 16, 16, 16]]})
tpl('leaf_block', [box(0, 0, 0, 16, 16, 16, 'l')])
tpl('leaf_carpet', [box(0, 0, 0, 16, 1, 16, 'l')])
for c in ['orange', 'red', 'yellow', 'brown', 'mixed']:
    hol(f'{c}_autumn_leaves', [('leaf_block', None)], {'l': own(f'leaves_{c}')}, H(I('leaves', 0), I_dye(c if c != 'mixed' else 'orange'), I_dye('red') if c == 'mixed' else None, 8),
        rotmode='none', sound='plant', hard=0.2, boxes={'d': [[0, 0, 0, 16, 16, 16]]})
    hol(f'{c}_autumn_leaves_carpet', [('leaf_carpet', None)], {'l': own(f'leaves_{c}')}, (['LL'], {'L': I(f'craftsman:{c}_autumn_leaves')}, 6),
        rotmode='none', sound='plant', hard=0.1, passable=True, boxes={'d': [[0, 0, 0, 16, 1, 16]]})
