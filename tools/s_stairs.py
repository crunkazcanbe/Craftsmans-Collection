"""Stairs & balconies: 5 stair designs with handrails toggled by shears (none / left / right / both), railings,
balconies and platforms, all joining side by side."""
from core import *


def steps(kind):
    els = []
    if kind == 'bulk':
        for i in range(4): els.append(box(4 * i, 0, 0, 4 * i + 4, 4 * i + 4, 16, up='t'))
    elif kind == 'terrace':
        els += [box(0, 0, 0, 8, 6, 16), box(8, 0, 0, 16, 14, 16), box(0, 6, 0, 9, 8, 16, 't'), box(8, 14, 0, 16, 16, 16, 't')]
    elif kind == 'compact':
        for i in range(4):
            a = 4 * i
            els += [box(a, max(0, a - 4), 0, a + 4, a + 4, 1.5), box(a, max(0, a - 4), 14.5, a + 4, a + 4, 16),
                    box(a, a + 2, 1.5, a + 4, a + 4, 14.5, 't')]
    elif kind == 'skyline':
        els += [box(0, 6, 0, 8, 8, 16, 't'), box(8, 14, 0, 16, 16, 16, 't'), box(15, 0, 2, 16, 14, 14), box(7, 0, 7, 8, 6, 9)]
    elif kind == 'loft':
        for i in range(4):
            a = 4 * i
            els += [box(a, a + 3, 2, a + 4, a + 4, 14, 't'), box(a, a, 0, a + 4, a + 5, 2), box(a, a, 14, a + 4, a + 5, 16)]
    return els


def stair_rail_n():
    els = []
    for i in range(4):
        a = 4 * i
        els.append(box(a, a + 12, 0, a + 4, a + 13.5, 2, 'r'))
    for x in (2, 10):
        base = (x // 4) * 4 + 4
        els.append(box(x - 0.75, base, 0.25, x + 0.75, x + 12.5, 1.75, 'r'))
    return els


def zflip(els):
    return rot_y(mirror_x(rot_y(els, 1)), 3)


tpl('srail_n', stair_rail_n())
tpl('srail_s', zflip(stair_rail_n()))
TYPES = ['bulk', 'terrace', 'compact', 'skyline', 'loft']
for k in TYPES: tpl(f'stairs_{k}', steps(k))
STAIR_BOX = {'d': [[0, 0, 0, 16, 8, 16], [8, 8, 0, 16, 16, 16]]}

# railing / balcony / platform (front edge = north) ------------------------------
tpl('railing_mid', [box(0, 13, 0, 16, 15, 2, 'r'), box(0, 1, 0, 16, 2, 2, 'r')] + [box(x - 0.75, 2, 0.25, x + 0.75, 13, 1.75, 'a') for x in (4, 8, 12)])
tpl('railing_end_w', [box(0, 0, 0, 2, 16, 2, 'a')])
tpl('railing_end_e', [box(14, 0, 0, 16, 16, 2, 'a')])
tpl('balcony_mid', [box(0, 0, 0, 16, 2, 16, 't'), box(0, 13, 0, 16, 15.5, 2.5, 'r'), box(0, 2, 0, 16, 3, 2, 'r')] +
    [y for x in (2, 6, 10, 14) for y in (box(x - 1, 3, 0.3, x + 1, 5, 1.7, 'a'), box(x - 0.6, 5, 0.5, x + 0.6, 10, 1.5, 'a'), box(x - 1, 10, 0.3, x + 1, 13, 1.7, 'a'))])
tpl('platform', [box(0, 14, 0, 16, 16, 16, 't'), box(0, 11, 1, 16, 14, 3, 'a'), box(0, 11, 13, 16, 14, 15, 'a')])
tpl('platform_leg_w', [box(1, 0, 1, 3, 11, 3, 'a'), box(1, 0, 13, 3, 11, 15, 'a')])
tpl('platform_leg_e', [box(13, 0, 1, 15, 11, 3, 'a'), box(13, 0, 13, 15, 11, 15, 'a')])

WC, EC = {'h': 'single|pos'}, {'h': 'single|neg'}
SSTONES = ['stone_bricks', 'mossy_stone_bricks', 'cobblestone', 'mossy_cobblestone', 'bricks', 'sandstone', 'red_sandstone',
           'nether_bricks', 'red_nether_bricks', 'quartz', 'granite', 'diorite', 'andesite', 'prismarine_bricks', 'dark_prismarine',
           'end_stone_bricks', 'purpur']
PAT = {'bulk': ['K  ', 'MM ', 'MMM'], 'terrace': ['M  ', 'MM ', 'MMK'], 'compact': ['MK ', 'M  ', 'MM '],
       'skyline': ['M  ', 'MK ', 'MM '], 'loft': ['K  ', 'MMM'], 'railing': ['MKM', 'M M'], 'balcony': ['MKM', 'MMM'],
       'platform': ['MMM', 'K K']}
mats = [(w, planks(w), planks(w), log(w), I_planks(w), 'wood') for w in WOODS] + \
       [(s, stone(s), stonetop(s), stone(s), I_stone(s), 'stone') for s in SSTONES]
K = I('ladder')
for m, a, t, r, ing, snd in mats:
    hard = 1.5 if snd == 'wood' else 2
    tx = {'a': a, 't': t, 'r': r if snd == 'wood' else a}
    for k in TYPES:
        block(f'{m}_{k}_stairs', 'stairs', [(f'stairs_{k}', None), ('srail_n', {'rail': '1|3'}), ('srail_s', {'rail': '2|3'})], tx,
              (PAT[k], {'M': ing, 'K': K}, 4), rotmode='stairs', rail=True, sound=snd, hard=hard, boxes=STAIR_BOX)
    block(f'{m}_railing', 'stairs', [('railing_mid', None), ('railing_end_w', WC), ('railing_end_e', EC)], tx,
          (PAT['railing'], {'M': ing, 'K': K}, 6), h='x', sound=snd, hard=hard, boxes={'d': [[0, 0, 0, 16, 24, 2.5]]})
    block(f'{m}_balcony', 'stairs', [('balcony_mid', None), ('railing_end_w', WC), ('railing_end_e', EC)], tx,
          (PAT['balcony'], {'M': ing, 'K': K}, 6), h='x', sound=snd, hard=hard,
          boxes={'d': [[0, 0, 0, 16, 2, 16], [0, 0, 0, 16, 24, 2.5]]})
    block(f'{m}_platform', 'stairs', [('platform', None), ('platform_leg_w', WC), ('platform_leg_e', EC)], tx,
          (PAT['platform'], {'M': ing, 'K': K}, 6), h='x', sound=snd, hard=hard, topSolid=True,
          boxes={'d': [[0, 14, 0, 16, 16, 16]]})
