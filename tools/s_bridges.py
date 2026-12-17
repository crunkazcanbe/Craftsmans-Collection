"""Bridges: rope, log, rail (trestle), stone, balustrade, iron, glass and red asian bridges that join into one span
(end posts appear only at the ends), bridge stairs, piers that stack, bridge torches / lanterns."""
from core import *

ENDN, ENDS = {'h': 'single|pos'}, {'h': 'single|neg'}   # no neighbour at north (z=0) / south (z=16)


def both_sides(els): return els + mirror_x(els)


# rope bridge -------------------------------------------------------------------
tpl('rope_deck', [box(1.5, 0, z + 0.25, 14.5, 1.5, z + 1.75, 'a') for z in range(0, 16, 2)] +
    both_sides([box(1, 1, 0, 2, 2, 16, 'r'), box(1, 10, 0, 2, 11, 16, 'r'), box(1.2, 2, 3.5, 1.8, 10, 4.1, 'r'), box(1.2, 2, 11.5, 1.8, 10, 12.1, 'r')]))
tpl('rope_post_n', both_sides([box(0, 0, 0, 2.5, 13, 2.5, 'b')]))
tpl('rope_post_s', both_sides([box(0, 0, 13.5, 2.5, 13, 16, 'b')]))
# log bridge
tpl('log_deck', [box(0, 0, z, 16, 3, z + 4, 'a', side='a') for z in (0, 4, 8, 12)] + both_sides([box(0.5, 8, 0, 2, 9.5, 16, 'a')]))
tpl('log_post_n', both_sides([box(0, 0, 0, 2.5, 12, 2.5, 'b')]))
tpl('log_post_s', both_sides([box(0, 0, 13.5, 2.5, 12, 16, 'b')]))
# rail (trestle) bridge: flat solid top so minecart rails can sit on it
tpl('rail_deck', [box(0, 13, 0, 16, 16, 16, 'a'), box(1, 0, 6, 3, 13, 10, 'b'), box(13, 0, 6, 15, 13, 10, 'b'),
                  box(3, 9, 7, 13, 11, 9, 'b'), box(1, 11, 1, 3, 13, 15, 'b'), box(13, 11, 1, 15, 13, 15, 'b')])
# stone bridge
tpl('stone_deck', [box(0, 0, 0, 16, 4, 16, 'a')] + both_sides([box(0, 4, 0, 2, 9, 16, 'a'), box(-0.0, 9, 0, 2.5, 10.5, 16, 'c')]))
tpl('stone_post_n', both_sides([box(0, 0, 0, 3, 12, 3, 'a'), box(-0.0, 12, 0, 3.5, 13, 3.5, 'c')]))
tpl('stone_post_s', both_sides([box(0, 0, 13, 3, 12, 16, 'a'), box(0, 12, 12.5, 3.5, 13, 16, 'c')]))
# balustrade bridge
tpl('balustrade_deck', [box(0, 0, 0, 16, 4, 16, 'a')] + both_sides(
    [box(0, 4, 0, 2, 5, 16, 'c'), box(0, 10, 0, 2.5, 11.5, 16, 'c')] +
    [x for z in (2, 6, 10, 14) for x in (box(0.4, 5, z - 1, 1.6, 6, z + 1, 'a'), box(0.6, 6, z - 0.7, 1.4, 8.5, z + 0.7, 'a'), box(0.3, 8.5, z - 1.1, 1.7, 10, z + 1.1, 'a'))]))
# iron bridge (lattice)
tpl('iron_deck', [box(0, 0, 0, 16, 2, 16, 'a')] + both_sides(
    [box(0.5, 2, 0, 1.5, 3, 16, 'b'), box(0.5, 10, 0, 1.5, 11, 16, 'b')] +
    [box(0.6, 3, z, 1.4, 10, z + 0.8, 'b') for z in (0, 4, 8, 12)] +
    [box(0.7, 6, 1, 1.3, 7, 15, 'b', rot={'origin': [1, 6.5, 8], 'axis': 'x', 'angle': 22.5})]))
tpl('glass_deck', [box(0, 0, 0, 16, 1, 16, 'g'), box(0, 0, 0, 16, 1.2, 1, 'b'), box(0, 0, 15, 16, 1.2, 16, 'b')] + both_sides(
    [box(0.5, 1, 0, 1.5, 2, 16, 'b'), box(0.5, 10, 0, 1.5, 11, 16, 'b'), box(1, 2, 0, 1.2, 10, 16, 'g', only=['west', 'east'])]))
tpl('asian_deck', [box(0, 0, 0, 16, 3, 16, 'a')] + both_sides(
    [box(0.5, 9, 0, 2, 10.5, 16, 'b'), box(0.5, 5, 0, 2, 6, 16, 'b')] + [box(0.6, 3, z, 1.9, 9, z + 1.3, 'b') for z in (3, 11)]))
tpl('asian_post_n', both_sides([box(0, 0, 0, 3, 13, 3, 'b'), box(0.5, 13, 0.5, 2.5, 14, 2.5, 'c')]))
tpl('asian_post_s', both_sides([box(0, 0, 13, 3, 13, 16, 'b'), box(0.5, 13, 13.5, 2.5, 14, 15.5, 'c')]))

BOXES = {'d': [[0, 0, 0, 16, 3, 16], [0, 0, 0, 2, 16, 16], [14, 0, 0, 16, 16, 16]]}
BSTONES = ['cobblestone', 'mossy_cobblestone', 'stone_bricks', 'mossy_stone_bricks', 'bricks', 'sandstone', 'red_sandstone',
           'nether_bricks', 'red_nether_bricks', 'prismarine_bricks', 'granite', 'diorite', 'andesite', 'end_stone_bricks', 'quartz', 'purpur']


def bridge(bid, deck, posts, tex, rec, sound='wood', boxes=BOXES, **k):
    parts = [(deck, None)]
    if posts: parts += [(posts + '_n', ENDN), (posts + '_s', ENDS)]
    block(bid, 'bridges', parts, tex, rec, h='z', sound=sound, hard=1.5 if sound == 'wood' else 2.5, boxes=boxes, **k)


# ---- bridge stairs (east-high) -----------------------------------------------
def stair_deck(kind):
    els = []
    for i in range(4):
        a = 4 * i
        if kind == 'solid': els.append(box(a, 0, 0, a + 4, a + 4, 16, 'a'))
        else: els.append(box(a, a + 1, 1.5, a + 4, a + 3, 14.5, 'a'))
    return els


def stair_rail(tex, post_tex, solid):
    els = []
    for i in range(4):
        a = 4 * i
        els.append(box(a, a + 11, 0.5, a + 4, a + 12, 1.5, tex))
        els.append(box(a + 1.5, a + (4 if solid else 2), 0.6, a + 2.3, a + 11, 1.4, post_tex))
    return els + [box(x, y, 16 - z2, x2, y2, 16 - z1, t) for (x, y, z1, x2, y2, z2, t) in
                  [(e['from'][0], e['from'][1], e['from'][2], e['to'][0], e['to'][1], e['to'][2], tex) for e in els]]


tpl('bstair_rope', stair_deck('thin') + stair_rail('r', 'r', False))
tpl('bstair_log', stair_deck('thin') + stair_rail('a', 'a', False))
tpl('bstair_stone', stair_deck('solid') + stair_rail('c', 'a', True))
STAIR_BOX = {'d': [[0, 0, 0, 16, 8, 16], [8, 8, 0, 16, 16, 16]]}


def bstair(bid, t, tex, src, sound='wood'):
    block(bid, 'bridges', [(t, None)], tex, (['B  ', 'BB '], {'B': I(f'craftsman:{src}')}, 2), rotmode='stairs', sound=sound,
          hard=1.5 if sound == 'wood' else 2.5, boxes=STAIR_BOX)


# ---- piers ------------------------------------------------------------------------
tpl('pier_body', [box(4, 0, 4, 12, 16, 12, 'a')])
tpl('pier_cap', [box(2, 12, 2, 14, 14, 14, 'a'), box(0, 14, 2, 16, 16, 14, 'b')])
tpl('pier_base', [box(2, 0, 2, 14, 3, 14, 'a')])


def pier(bid, a, b, rec, sound):
    block(bid, 'bridges', [('pier_body', None), ('pier_cap', {'v': 'single|neg'}), ('pier_base', {'v': 'single|pos'})], {'a': a, 'b': b},
          rec, v=True, sound=sound, hard=2, boxes={'d': [[2, 0, 2, 14, 16, 14]]}, topSolid=True)


ROPE, STR, STICK = own('rope'), I('string'), I('stick')
for w in WOODS:
    bridge(f'{w}_rope_bridge', 'rope_deck', 'rope_post', {'a': planks(w), 'b': log(w), 'r': ROPE},
           (['T T', 'PPP'], {'T': STR, 'P': I_slab(w)}, 3))
    bridge(f'{w}_log_bridge', 'log_deck', 'log_post', {'a': log(w), 'b': log(w)}, (['S S', 'LLL'], {'S': STICK, 'L': I_log(w)}, 3))
    bridge(f'{w}_rail_bridge', 'rail_deck', None, {'a': planks(w), 'b': log(w)}, (['PPP', 'L L'], {'P': I_slab(w), 'L': I_log(w)}, 3),
           boxes={'d': [[0, 13, 0, 16, 16, 16], [1, 0, 6, 15, 13, 10]]}, topSolid=True)
    bstair(f'{w}_rope_bridge_stairs', 'bstair_rope', {'a': planks(w), 'r': ROPE}, f'{w}_rope_bridge')
    bstair(f'{w}_log_bridge_stairs', 'bstair_log', {'a': log(w)}, f'{w}_log_bridge')
    pier(f'{w}_bridge_pier', log(w), planks(w), (['L', 'L', 'L'], {'L': I_log(w)}, 3), 'wood')
for s in BSTONES:
    t = {'a': stone(s), 'c': stonetop(s)}
    bridge(f'{s}_bridge', 'stone_deck', 'stone_post', t, (['M M', 'MMM'], {'M': I_stone(s)}, 3), 'stone')
    bridge(f'{s}_balustrade_bridge', 'balustrade_deck', None, t, (['MXM', 'MMM'], {'M': I_stone(s), 'X': I('stone_slab', 0)}, 3), 'stone')
    bstair(f'{s}_bridge_stairs', 'bstair_stone', t, f'{s}_bridge', 'stone')
    pier(f'{s}_bridge_pier', stone(s), stonetop(s), (['M', 'M', 'M'], {'M': I_stone(s)}, 3), 'stone')
bridge('iron_bridge', 'iron_deck', None, {'a': mc('iron_block'), 'b': own('metal_frame')}, (['N N', 'III'], {'N': I('iron_nugget'), 'I': I('iron_ingot')}, 3), 'metal')
bridge('glass_bridge', 'glass_deck', None, {'g': own('window_glass'), 'b': own('metal_frame')}, (['G G', 'III'], {'G': I('glass'), 'I': I('iron_ingot')}, 3), 'glass', layer='cutout')
bridge('asian_red_bridge', 'asian_deck', 'asian_post', {'a': planks('dark_oak'), 'b': concrete('red'), 'c': mc('gold_block')},
       (['D D', 'PPP'], {'D': I_dye('red'), 'P': I_planks('dark_oak')}, 3))
bstair('iron_bridge_stairs', 'bstair_log', {'a': own('metal_frame')}, 'iron_bridge', 'metal')
bstair('asian_red_bridge_stairs', 'bstair_log', {'a': concrete('red')}, 'asian_red_bridge')
pier('iron_bridge_pier', own('metal_frame'), mc('iron_block'), (['I', 'N', 'I'], {'I': I('iron_ingot'), 'N': I('iron_nugget')}, 3), 'metal')

# ---- bridge lights -----------------------------------------------------------
tpl('bridge_torch', [box(7, 0, 7, 9, 12, 9, 'a'), box(6, 12, 6, 10, 13, 10, 'm'), box(7, 13, 7, 9, 16, 9, 'f', shade=False)])
tpl('bridge_lantern', [box(7, 0, 7, 9, 16, 9, 'a'), box(8, 14, 7.5, 13, 15, 8.5, 'm'), box(10, 7, 6.5, 13, 12, 9.5, 'l', shade=False),
                       box(9.5, 12, 6, 13.5, 13, 10, 'm'), box(9.5, 6, 6, 13.5, 7, 10, 'm'), box(11, 13, 7.5, 12, 14, 8.5, 'm')])
block('bridge_torch', 'bridges', [('bridge_torch', None)], {'a': log('spruce'), 'm': own('metal_frame'), 'f': own('flame')},
      (['T', 'S', 'S'], {'T': I('torch'), 'S': STICK}, 2), on='lit', onDefault=True, light=14, particle='flame', flames=[[8, 16.5, 8]],
      hard=0.5, passable=True)
block('bridge_lantern', 'bridges', [('bridge_lantern', None)], {'a': log('spruce'), 'm': own('metal_frame'), 'l': own('lantern_glow')},
      (['N', 'T', 'S'], {'N': I('iron_nugget'), 'T': I('torch'), 'S': STICK}, 2), on='lit', onDefault=True, light=15, hard=0.5,
      passable=True)
