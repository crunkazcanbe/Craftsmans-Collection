"""Windows: openable windows that merge into big windows, shutters, louvered shutters, curtains, curtain rods, blinds,
parapets/sills, gothic windows, arrow slits, mosaic glass, one-way glass."""
from core import *

TOPC, BOTC, WC, EC = {'v': 'single|neg'}, {'v': 'single|pos'}, {'h': 'single|pos'}, {'h': 'single|neg'}
CLOSED, OPEN = {'on': 'false'}, {'on': 'true'}

# ---------------------------------------------------------------- casement windows
tpl('win_top', [box(0, 14, 6, 16, 16, 10)])
tpl('win_sill', [box(0, 0, 6, 16, 2, 10), box(-0.0, 0, 4, 16, 1, 6)])
tpl('win_jamb_w', [box(0, 0, 6, 2, 16, 10)])
tpl('win_jamb_e', [box(14, 0, 6, 16, 16, 10)])
tpl('win_glass', [box(0, 0, 7.5, 16, 16, 8.5, 'g', only=['north', 'south'])])
tpl('win_sash_w', [box(1, 1, 8, 2, 15, 16, 'a', only=['up', 'down', 'north', 'south']), box(1.2, 1, 8.5, 1.8, 15, 15.5, 'g', only=['west', 'east'])])
tpl('win_sash_e', mirror_x(TPL['win_sash_w']))
tpl('win_arch', [box(2, 13, 6.5, 5, 14, 9.5), box(2, 11, 6.5, 3, 13, 9.5), box(11, 13, 6.5, 14, 14, 9.5), box(13, 11, 6.5, 14, 13, 9.5),
                 box(7, 13.5, 6.5, 9, 14, 9.5)])
tpl('win_cross', [box(7.5, 0, 6.5, 8.5, 16, 9.5), box(0, 7.5, 6.5, 16, 8.5, 9.5)])
tpl('win_grid', [box(x - 0.25, 0, 7, x + 0.25, 16, 9) for x in (4, 8, 12)] + [box(0, y - 0.25, 7, 16, y + 0.25, 9) for y in (4, 8, 12)])
tpl('win_slim_top', [box(0, 15, 6.5, 16, 16, 9.5)])
tpl('win_slim_sill', [box(0, 0, 6.5, 16, 1, 9.5)])
tpl('win_slim_w', [box(0, 0, 6.5, 1, 16, 9.5)])
tpl('win_slim_e', [box(15, 0, 6.5, 16, 16, 9.5)])

WIN_TYPES = {
    'window': ([], ['M M', 'MGM']),
    'arched_window': (['win_arch'], ['MMM', 'MGM']),
    'four_window': (['win_cross'], ['MGM', 'GMG', 'MGM']),
    'pane_window': (['win_grid'], ['MGM', 'MGM']),
}


def window(bid, a, ing, extra, pat, sound='wood', hard=1.5):
    slim = 'pane_window' in bid
    frame = [('win_slim_top' if slim else 'win_top', TOPC), ('win_slim_sill' if slim else 'win_sill', BOTC),
             ('win_slim_w' if slim else 'win_jamb_w', WC), ('win_slim_e' if slim else 'win_jamb_e', EC)]
    parts = frame + [('win_glass', CLOSED), ('win_sash_w', dict(OPEN, **WC)), ('win_sash_e', dict(OPEN, **EC))] + [(x, CLOSED) for x in extra]
    block(bid, 'windows', parts, {'a': a, 'g': own('window_glass')}, (pat, {'M': ing, 'G': I_glasspane()}, 2),
          v=True, h='x', on='open', sound=sound, hard=hard, layer='cutout',
          boxes={'d': [[0, 0, 6, 16, 16, 10]], 'on': [[0, 0, 6, 2, 16, 10], [14, 0, 6, 16, 16, 10]]})


FRAME_STONES = ['stone', 'stone_bricks', 'sandstone', 'red_sandstone', 'quartz', 'granite', 'diorite', 'andesite', 'bricks',
                'nether_bricks', 'prismarine_bricks', 'dark_prismarine', 'end_stone_bricks', 'purpur']
for t, (extra, pat) in WIN_TYPES.items():
    for w in WOODS:
        window(f'{w}_plank_{t}', planks(w), I_planks(w), extra, pat)
        window(f'{w}_log_{t}', log(w), I_log(w), extra, pat)
    for s in FRAME_STONES:
        window(f'{s}_{t}', stone(s), I_stone(s), extra, pat, 'stone', 2)
    window(f'metal_{t}', own('metal_frame'), I('iron_ingot'), extra, pat, 'metal', 3)

# ---------------------------------------------------------------- shutters
def shutter_panel(louver):
    els = [box(0, 0, 14, 1.5, 16, 16), box(14.5, 0, 14, 16, 16, 16), box(1.5, 7.5, 14, 14.5, 8.5, 16)]
    if louver:
        for y in range(1, 16, 2):
            if 7 <= y <= 8: continue
            els.append(box(1.5, y, 14.4, 14.5, y + 1.3, 15.6, rot={'origin': [8, y + 0.6, 15], 'axis': 'x', 'angle': -22.5}))
    else:
        els.append(box(1.5, 0, 14.5, 14.5, 16, 15.5, 'b'))
    return els


for lv in (False, True):
    n = 'louvered_shutter' if lv else 'shutter'
    tpl(f'{n}_closed', shutter_panel(lv))
    tpl(f'{n}_open_w', rot_y(shutter_panel(lv), 1))
    tpl(f'{n}_open_e', mirror_x(rot_y(shutter_panel(lv), 1)))
tpl('shutter_rail_top', [box(1.5, 14.5, 14, 14.5, 16, 16)])
tpl('shutter_rail_bot', [box(1.5, 0, 14, 14.5, 1.5, 16)])
tpl('shutter_rail_top_o', rot_y(TPL['shutter_rail_top'], 1))
tpl('shutter_rail_bot_o', rot_y(TPL['shutter_rail_bot'], 1))
tpl('shutter_rail_top_oe', mirror_x(TPL['shutter_rail_top_o']))
tpl('shutter_rail_bot_oe', mirror_x(TPL['shutter_rail_bot_o']))


def shutter(bid, n, a, b, rec, sound='wood'):
    ow, oe = dict(OPEN, h='single|pos|both'), dict(OPEN, h='neg')
    parts = [(f'{n}_closed', CLOSED), (f'{n}_open_w', ow), (f'{n}_open_e', oe),
             ('shutter_rail_top', dict(CLOSED, **TOPC)), ('shutter_rail_bot', dict(CLOSED, **BOTC)),
             ('shutter_rail_top_o', dict(ow, **TOPC)), ('shutter_rail_bot_o', dict(ow, **BOTC)),
             ('shutter_rail_top_oe', dict(oe, **TOPC)), ('shutter_rail_bot_oe', dict(oe, **BOTC))]
    block(bid, 'windows', parts, {'a': a, 'b': b}, rec, v=True, h='x', on='open', pf='wall', sound=sound,
          boxes={'d': [[0, 0, 14, 16, 16, 16]], 'on': [[0, 0, 0, 2, 16, 16]]})


for w in WOODS:
    shutter(f'{w}_shutter', 'shutter', planks(w), planks(w), (['PS', 'PS', 'PS'], {'S': I('stick'), 'P': I_planks(w)}, 2))
    shutter(f'{w}_louvered_shutter', 'louvered_shutter', planks(w), planks(w), (['S S', 'PPP', 'S S'], {'S': I('stick'), 'P': I_slab(w)}, 2))
shutter('iron_shutter', 'shutter', own('metal_frame'), mc('iron_block'), (['N N', 'III', 'N N'], {'N': I('iron_nugget'), 'I': I('iron_ingot')}, 2), 'metal')

# ---------------------------------------------------------------- curtains + rods
def folds(x0, x1, z0, depth, y0=0, y1=15):
    els = []
    for i, x in enumerate(range(int(x0), int(x1), 2)):
        dz = 0.8 if i % 2 else 0
        els.append(box(x, y0, z0 + dz, min(x + 2, x1), y1, z0 + dz + depth, 'c'))
    return els


tpl('curtain_closed', folds(0, 16, 12.5, 1.2, 0, 16))
tpl('curtain_open', folds(0, 4, 11.5, 2.5, 0, 16) + folds(12, 16, 11.5, 2.5, 0, 16))
tpl('curtain_rod', [box(0, 14.5, 14, 16, 15.5, 15, 'r')])
tpl('curtain_rod_cap_w', [box(0, 14, 13.5, 1, 16, 16, 'r')])
tpl('curtain_rod_cap_e', [box(15, 14, 13.5, 16, 16, 16, 'r')])
for c in COLORS:
    parts = [('curtain_closed', CLOSED), ('curtain_open', OPEN), ('curtain_rod', TOPC),
             ('curtain_rod_cap_w', dict(TOPC, **WC)), ('curtain_rod_cap_e', dict(TOPC, **EC))]
    block(f'{c}_curtain', 'windows', parts, {'c': wool(c), 'r': mc('gold_block'), 'a': wool(c)},
          (['S', 'W', 'W'], {'S': I('stick'), 'W': I_wool(c)}, 2), v=True, h='x', on='open', pf='wall', sound='cloth', hard=0.5,
          passable=True, boxes={'d': [[0, 0, 12, 16, 16, 15]]})

tpl('rod_bar', [box(0, 12.5, 12.5, 16, 13.5, 13.5, 'a'), box(7, 12, 13.5, 9, 14, 16, 'a')])
tpl('rod_end_w', [box(0, 12, 12, 1.5, 14, 14, 'a')])
tpl('rod_end_e', [box(14.5, 12, 12, 16, 14, 14, 'a')])
rods = [(f'{w}_curtain_rod', planks(w), (['SPS'], {'S': I('stick'), 'P': I_planks(w)}, 4)) for w in WOODS] + \
       [('iron_curtain_rod', own('metal_frame'), (['NIN'], {'N': I('iron_nugget'), 'I': I('iron_ingot')}, 4)),
        ('golden_curtain_rod', mc('gold_block'), (['NIN'], {'N': I('gold_nugget'), 'I': I('gold_ingot')}, 4))]
for bid, a, rec in rods:
    block(bid, 'windows', [('rod_bar', None), ('rod_end_w', WC), ('rod_end_e', EC)], {'a': a}, rec, h='x', pf='wall',
          sound='metal' if 'iron' in bid or 'gold' in bid else 'wood', hard=0.5, passable=True)

# ---------------------------------------------------------------- blinds
tpl('blind_slats', [box(0, y, 13, 16, y + 1.6, 13.4, 'a', rot={'origin': [8, y + 0.8, 13.2], 'axis': 'x', 'angle': 22.5}) for y in range(0, 16, 2)]
    + [box(3, 0, 13.6, 3.4, 16, 14, 'b'), box(12.6, 0, 13.6, 13, 16, 14, 'b')])
tpl('blind_head', [box(0, 14.5, 12, 16, 16, 15, 'a')])
tpl('blind_rolled', [box(0, 11, 12.2, 16, 14.5, 14.8, 'a')])
tpl('blind_cord', [box(14, 0, 13.2, 14.5, 16, 13.7, 'b')])
for w in WOODS:
    parts = [('blind_slats', CLOSED), ('blind_head', TOPC), ('blind_rolled', dict(OPEN, **TOPC)), ('blind_cord', None)]
    block(f'{w}_blinds', 'windows', parts, {'a': planks(w), 'b': wool('white')}, (['SSS', 'PPP', 'PPP'], {'S': I('string'), 'P': I_slab(w)}, 4),
          v=True, h='x', on='open', pf='wall', hard=0.5, passable=True, boxes={'d': [[0, 0, 12, 16, 16, 15]]})

# ---------------------------------------------------------------- parapets / sills
tpl('parapet_body', [box(0, 0, 2, 16, 10, 14), box(0, 10, 0, 16, 12, 16, up='t')])
tpl('parapet_end_w', [box(0, 0, 1, 2, 10, 15)])
tpl('parapet_end_e', [box(14, 0, 1, 16, 10, 15)])
par = [(f'{w}_plank_parapet', planks(w), planks(w), I_slab(w), 'wood') for w in WOODS] + \
      [(f'{w}_log_parapet', log(w), logtop(w), I_log(w), 'wood') for w in WOODS] + \
      [(f'{s}_parapet', stone(s), stonetop(s), I_stone(s), 'stone') for s in FRAME_STONES]
for bid, a, t, ing, snd in par:
    block(bid, 'windows', [('parapet_body', None), ('parapet_end_w', WC), ('parapet_end_e', EC)], {'a': a, 't': t},
          (['MMM', ' M '], {'M': ing}, 4), h='x', sound=snd, hard=1.5 if snd == 'wood' else 2,
          boxes={'d': [[0, 0, 0, 16, 12, 16]]})

# ---------------------------------------------------------------- gothic windows + arrow slits
tpl('gothic_jambs', [box(0, 0, 5, 3, 16, 11), box(13, 0, 5, 16, 16, 11)])
tpl('gothic_glass', [box(3, 0, 7.5, 13, 16, 8.5, 'g', only=['north', 'south'])])
tpl('gothic_sill', [box(3, 0, 4, 13, 2, 12)])
tpl('gothic_arch', [box(3, 9, 5, 4, 16, 11), box(4, 11.5, 5, 5, 16, 11), box(5, 13, 5, 6, 16, 11), box(6, 14, 5, 7, 16, 11),
                    box(12, 9, 5, 13, 16, 11), box(11, 11.5, 5, 12, 16, 11), box(10, 13, 5, 11, 16, 11), box(9, 14, 5, 10, 16, 11),
                    box(7, 15, 5, 9, 16, 11)])
GOTHIC = ['stone_bricks', 'sandstone', 'red_sandstone', 'quartz', 'nether_bricks', 'end_stone_bricks', 'dark_prismarine', 'purpur', 'bricks']
for s in GOTHIC:
    block(f'{s}_gothic_window', 'windows', [('gothic_jambs', None), ('gothic_glass', None), ('gothic_sill', BOTC), ('gothic_arch', TOPC)],
          {'a': stone(s), 'g': own('gothic_glass')}, (['M M', 'MGM', 'M M'], {'M': I_stone(s), 'G': I('glass')}, 2),
          v=True, sound='stone', hard=2, boxes={'d': [[0, 0, 5, 16, 16, 11]]})

slit = [box(0, 0, 0, 4, 16, 16), box(12, 0, 0, 16, 16, 16), box(4, 0, 0, 7, 7, 16), box(4, 9, 0, 7, 16, 16),
        box(9, 0, 0, 12, 7, 16), box(9, 9, 0, 12, 16, 16), box(7, 0, 0, 9, 3, 16), box(7, 13, 0, 9, 16, 16)]
tpl('arrow_slit', slit)
for s in ['cobblestone', 'stone_bricks', 'mossy_stone_bricks', 'sandstone', 'red_sandstone', 'nether_bricks', 'end_stone_bricks', 'bricks', 'dark_prismarine']:
    block(f'{s}_arrow_slit', 'windows', [('arrow_slit', None)], {'a': stone(s)}, (['M M', 'M M', 'M M'], {'M': I_stone(s)}, 3),
          sound='stone', hard=2.5, boxes={'d': [[0, 0, 0, 16, 16, 16]]}, topSolid=True)

# ---------------------------------------------------------------- mosaic + one-way glass
tpl('full_glass', [box(0, 0, 0, 16, 16, 16, 'g')])
for c in COLORS:
    block(f'{c}_mosaic_glass', 'windows', [('full_glass', None)], {'g': own(f'mosaic_{c}')},
          (['GD', 'DG'], {'G': I('stained_glass', CMETA[c]), 'D': I('iron_nugget')}, 4), rotmode='none', full=True, sound='glass',
          hard=0.3, layer='translucent')
    pane(f'{c}_mosaic_glass_pane', 'windows', own(f'mosaic_{c}'), own(f'mosaic_{c}'),
         (['GGG', 'GGG'], {'G': I(f'craftsman:{c}_mosaic_glass')}, 16))
tpl('one_way', [box(0, 0, 0, 16, 16, 16, 'g', skip=['north'])])
tpl('one_way_pane', [box(0, 0, 7, 16, 16, 9, 'g', skip=['north'])])
block('one_way_glass', 'windows', [('one_way', None)], {'g': own('one_way_glass')},
      (['GGG', 'GOG', 'GGG'], {'G': I('glass'), 'O': I('obsidian')}, 8), sound='glass', hard=0.5, layer='translucent',
      boxes={'d': [[0, 0, 0, 16, 16, 16]]}, name='One-Way Glass')
block('one_way_glass_pane', 'windows', [('one_way_pane', None)], {'g': own('one_way_glass')},
      (['GGG', 'GGG'], {'G': I('craftsman:one_way_glass')}, 16), sound='glass', hard=0.3, layer='translucent', name='One-Way Glass Pane')
