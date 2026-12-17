"""Furniture (classic wooden set, complements Pride Furniture's appliances): chairs/stools you sit on, tables that merge
(legs only at outer corners), desks that join, drawers / bookshelves / wardrobes / counters / cabinets that store items,
kitchen sink that fills buckets and bottles, couches and chaises in 16 colours that join into sofas."""
from core import *

N_, E_, S_, W_ = 'north', 'east', 'south', 'west'
WC, EC = {'h': 'single|pos'}, {'h': 'single|neg'}
_i = [0]


def rec_wood(w):
    r = coded(I_planks(w), _i[0], I_slab(w), I('stick')); return r


def legs(h, inset=1, t=2, tex='b'):
    return [box(x, 0, z, x + t, h, z + t, tex) for x in (inset, 16 - inset - t) for z in (inset, 16 - inset - t)]


def front(x0, y0, x1, y1, knob=True, z=1):
    els = [box(x0, y0, z - 0.5, x1, y1, z, 'a')]
    if knob: els.append(box((x0 + x1) / 2 - 1, (y0 + y1) / 2 - 0.5, z - 1.2, (x0 + x1) / 2 + 1, (y0 + y1) / 2 + 0.5, z - 0.5, 'm'))
    return els


def door_pair(y0, y1, z=1):
    return [box(1.5, y0, z - 0.5, 7.8, y1, z, 'a'), box(8.2, y0, z - 0.5, 14.5, y1, z, 'a'),
            box(6.5, (y0 + y1) / 2 - 1.5, z - 1.2, 7.2, (y0 + y1) / 2 + 1.5, z - 0.5, 'm'), box(8.8, (y0 + y1) / 2 - 1.5, z - 1.2, 9.5, (y0 + y1) / 2 + 1.5, z - 0.5, 'm')]


BODY = [box(0, 0, 1, 16, 16, 16, 'b', up='t')]
SHAPES = {
    # name: (parts, flags)
    'chair': ([(legs(7, 3, 1.5) + [box(3, 7, 3, 13, 8.5, 13, 't'), box(3, 8.5, 11.5, 4.5, 19, 13, 'b'), box(11.5, 8.5, 11.5, 13, 19, 13, 'b'),
               box(4.5, 12, 12, 11.5, 18, 12.6, 't')], None)], {'seat': 0.32}),
    'modern_chair': ([([box(3, 0, 3, 4, 8, 13, 'b'), box(12, 0, 3, 13, 8, 13, 'b'), box(3, 6.5, 3, 13, 8, 13, 't'), box(3, 8, 12, 13, 18, 13.5, 't')], None)], {'seat': 0.3}),
    'striped_chair': ([(legs(7, 3, 1.5) + [box(3, 7, 3, 13, 8.5, 13, 't'), box(3, 8.5, 11.5, 4.5, 19, 13, 'b'), box(11.5, 8.5, 11.5, 13, 19, 13, 'b')] +
                       [box(4.5, y, 12, 11.5, y + 1.2, 12.6, 't') for y in (10, 13, 16)], None)], {'seat': 0.32}),
    'stool_chair': ([(legs(10, 4, 1.5) + [box(4, 10, 4, 12, 11.5, 12, 't'), box(5.5, 4, 4, 10.5, 5, 5.5, 'b'), box(5.5, 4, 10.5, 10.5, 5, 12, 'b')], None)], {'seat': 0.45}),
    'end_table': ([(legs(12, 2) + [box(1, 12, 1, 15, 14, 15, 't'), box(2.5, 8, 2.5, 13.5, 12, 13.5, 'b')] + front(4, 8.5, 12, 11.5, z=2.5), None)], {'store': 9}),
    'drawer': ([(BODY + front(1.5, 1.5, 14.5, 14.5), None)], {'store': 9}),
    'double_drawer': ([(BODY + front(1.5, 8.5, 14.5, 14.5) + front(1.5, 1.5, 14.5, 7.5), None)], {'store': 18}),
    'triple_drawer': ([(BODY + front(1.5, 11, 14.5, 15) + front(1.5, 6, 14.5, 10) + front(1.5, 1, 14.5, 5), None)], {'store': 27}),
    'large_drawer': ([(BODY + front(1.5, 8.5, 7.5, 14.5) + front(8.5, 8.5, 14.5, 14.5) + front(1.5, 1.5, 7.5, 7.5) + front(8.5, 1.5, 14.5, 7.5), None)], {'store': 27}),
    'lower_triple_drawer': ([([box(0, 0, 1, 16, 10, 16, 'b', up='t')] + front(1, 1.5, 5, 9) + front(6, 1.5, 10, 9) + front(11, 1.5, 15, 9), None)], {'store': 27}),
    'bookshelf': ([([box(0, 0, 1, 1, 16, 16, 'b'), box(15, 0, 1, 16, 16, 16, 'b'), box(1, 0, 15, 15, 16, 16, 'b'), box(1, 0, 1, 15, 1, 15, 't'),
                     box(1, 7.5, 1, 15, 8.5, 15, 't'), box(1, 15, 1, 15, 16, 15, 't'), box(1.5, 1, 4, 14.5, 7, 15, 'k'), box(1.5, 8.5, 5, 14.5, 14.5, 15, 'k')], None)], {'store': 18}),
    'bookshelf_drawer': ([([box(0, 0, 1, 1, 16, 16, 'b'), box(15, 0, 1, 16, 16, 16, 'b'), box(1, 0, 15, 15, 16, 16, 'b'), box(1, 0, 1, 15, 8, 15, 'b'),
                            box(1, 8, 1, 15, 9, 15, 't'), box(1, 15, 1, 15, 16, 15, 't'), box(1.5, 9, 5, 14.5, 15, 15, 'k')] + front(2, 1.5, 14, 7), None)], {'store': 18}),
    'bookshelf_cupboard': ([([box(0, 0, 1, 1, 16, 16, 'b'), box(15, 0, 1, 16, 16, 16, 'b'), box(1, 0, 15, 15, 16, 16, 'b'), box(1, 0, 1, 15, 8, 15, 'b'),
                              box(1, 8, 1, 15, 9, 15, 't'), box(1, 15, 1, 15, 16, 15, 't'), box(1.5, 9, 5, 14.5, 15, 15, 'k')] + door_pair(1, 7.5), None)], {'store': 18}),
    'lower_bookshelf_drawer': ([([box(0, 0, 1, 1, 10, 16, 'b'), box(15, 0, 1, 16, 10, 16, 'b'), box(1, 0, 15, 15, 10, 16, 'b'), box(1, 0, 1, 15, 4, 15, 'b'),
                                  box(1, 9, 1, 15, 10, 15, 't'), box(1.5, 4, 6, 14.5, 9, 15, 'k')] + front(2, 0.8, 14, 3.5), None)], {'store': 18}),
    'kitchen_cabinet': ([([box(0, 4, 8, 16, 16, 16, 'b')] + [box(1.5, 5, 7.5, 14.5, 15, 8, 'a'), box(12.5, 8, 6.8, 13.2, 12, 7.5, 'm')], None)], {'store': 9, 'pf': 'wall'}),
    'double_kitchen_cabinet': ([([box(0, 4, 8, 16, 16, 16, 'b')] + door_pair(5, 15, 8), None)], {'store': 18, 'pf': 'wall'}),
    'glass_kitchen_cabinet': ([([box(0, 4, 8, 16, 16, 16, 'b'), box(1.5, 5, 7.5, 14.5, 6, 8, 'a'), box(1.5, 14, 7.5, 14.5, 15, 8, 'a'), box(1.5, 6, 7.5, 2.5, 14, 8, 'a'),
                                 box(13.5, 6, 7.5, 14.5, 14, 8, 'a'), box(7.5, 6, 7.5, 8.5, 14, 8, 'a'), box(2.5, 6, 7.7, 13.5, 14, 7.8, 'g', only=['north', 'south']),
                                 box(1.5, 10, 9, 14.5, 10.5, 15.5, 't')], None)], {'store': 9, 'pf': 'wall'}),
}
# tables (c4: legs only at outer corners)
tpl('table_top', [box(0, 14, 0, 16, 16, 16, 't')])
tpl('ctable_top', [box(0, 6, 0, 16, 8, 16, 't')])
tpl('gtable_top', [box(0, 14.5, 0, 16, 15.5, 16, 'g'), box(0, 13.5, 0, 16, 14.5, 1, 'b'), box(0, 13.5, 15, 16, 14.5, 16, 'b'), box(0, 13.5, 1, 1, 14.5, 15, 'b'), box(15, 13.5, 1, 16, 14.5, 15, 'b')])
for nm, h in (('table', 14), ('ctable', 6), ('gtable', 13.5)):
    tpl(f'{nm}_leg_nw', [box(1, 0, 1, 3, h, 3, 'b')]); tpl(f'{nm}_leg_ne', [box(13, 0, 1, 15, h, 3, 'b')])
    tpl(f'{nm}_leg_sw', [box(1, 0, 13, 3, h, 15, 'b')]); tpl(f'{nm}_leg_se', [box(13, 0, 13, 15, h, 15, 'b')])
TABLES = {'table': ('table', 14, 16), 'coffee_table': ('ctable', 6, 8), 'glass_table': ('gtable', 13.5, 15.5)}
# desks + counters (join along x)
tpl('desk_top', [box(0, 14, 0, 16, 16, 16, 't'), box(0, 12, 14, 16, 14, 15, 'b')])
tpl('desk_leg_w', [box(1, 0, 1, 3, 14, 3, 'b'), box(1, 0, 13, 3, 14, 15, 'b'), box(1.5, 2, 3, 2.5, 3, 13, 'b')])
tpl('desk_leg_e', mirror_x(TPL['desk_leg_w']))
tpl('cdesk_side_w', [box(0, 0, 1, 1.5, 14, 16, 'b')])
tpl('cdesk_side_e', [box(14.5, 0, 1, 16, 14, 16, 'b')])
tpl('cdesk_back', [box(0, 2, 14.5, 16, 14, 15.5, 'b')])
tpl('mdesk_leg_w', [box(1, 0, 2, 2.5, 14, 14, 'b'), box(1, 0, 7, 2.5, 1, 9, 'b')])
tpl('mdesk_leg_e', mirror_x(TPL['mdesk_leg_w']))
tpl('counter_body', [box(0, 1, 1, 16, 14, 16, 'b'), box(0, 0, 2, 16, 1, 16, 'b'), box(0, 14, 0, 16, 16, 16, 's')])
tpl('counter_doors', door_pair(2, 13))
tpl('counter_drawer', front(1.5, 9, 14.5, 13) + [box(1.5, 2, 0.5, 14.5, 8, 1, 'a')])
tpl('counter_2drawer', front(1.5, 8, 14.5, 13) + front(1.5, 2, 14.5, 7))
tpl('counter_plain', [box(1.5, 2, 0.5, 14.5, 13, 1, 'a')])
tpl('sink', [box(0, 1, 1, 16, 10, 16, 'b'), box(0, 0, 2, 16, 1, 16, 'b'), box(0, 10, 1, 3, 14, 16, 'b'), box(13, 10, 1, 16, 14, 16, 'b'),
             box(3, 10, 13, 13, 14, 16, 'b'), box(3, 10, 1, 13, 14, 3, 'b'), box(3, 10, 3, 13, 11, 13, 'm'),
             box(0, 14, 0, 16, 16, 3, 's'), box(0, 14, 13, 16, 16, 16, 's'), box(0, 14, 3, 3, 16, 13, 's'), box(13, 14, 3, 16, 16, 13, 's'),
             box(7.25, 16, 13.5, 8.75, 21, 15, 'm'), box(7.25, 19.5, 10, 8.75, 21, 13.5, 'm'), box(6, 16, 14, 7, 17, 15, 'm'), box(9, 16, 14, 10, 17, 15, 'm')] + door_pair(2, 9))
# wardrobes (stack: crown on top, plinth at bottom)
tpl('wardrobe_body', [box(0, 0, 1, 16, 16, 16, 'b')])
tpl('wardrobe_doors', door_pair(0.5, 15.5))
tpl('wardrobe_crown', [box(0, 15, 0, 16, 16.5, 16, 't')])
tpl('wardrobe_plinth', [box(0, 0, 0.5, 16, 1.5, 16, 't')])
tpl('wardrobe_drawer', front(1.5, 1.5, 14.5, 5) + [box(1.5, 5.5, 0.5, 7.8, 15.5, 1, 'a'), box(8.2, 5.5, 0.5, 14.5, 15.5, 1, 'a'),
                                                   box(6.5, 9, -0.2, 7.2, 12, 0.5, 'm'), box(8.8, 9, -0.2, 9.5, 12, 0.5, 'm')])
tpl('wardrobe_modern', [box(1, 0.5, 0.5, 15, 15.5, 1, 'a'), box(13, 3, -0.3, 13.6, 13, 0.5, 'm')])
WARDROBES = {'wardrobe': ('wardrobe_doors', 27), 'double_wardrobe': ('wardrobe_drawer', 54), 'modern_wardrobe': ('wardrobe_modern', 27)}

for w in WOODS:
    tex = {'a': planks(w), 'b': planks(w), 't': planks(w), 'm': mc('iron_block'), 'k': own('books'), 'g': own('window_glass'),
           's': mc('stone_slab_top'), 'particle': planks(w)}
    for n, (parts, fl) in SHAPES.items():
        tp = f'f_{n}'
        tpl(tp, parts[0][0])
        b = {'d': [[0, 0, 0, 16, 10, 16]]} if 'chair' in n else None
        block(f'{w}_{n}', 'furniture', [(tp, None)], tex, rec_wood(w), hard=2, boxes=b, **fl); _i[0] += 1
    for n, (tp, ht, top) in TABLES.items():
        parts = [(f'{tp}_top', None), (f'{tp}_leg_nw', {N_: 'false', W_: 'false'}), (f'{tp}_leg_ne', {N_: 'false', E_: 'false'}),
                 (f'{tp}_leg_sw', {S_: 'false', W_: 'false'}), (f'{tp}_leg_se', {S_: 'false', E_: 'false'})]
        block(f'{w}_{n}', 'furniture', parts, tex, rec_wood(w), rotmode='none', c4=True, hard=2, layer='cutout',
              boxes={'d': [[0, top - 2, 0, 16, top, 16], [1, 0, 1, 15, 1, 15]]}); _i[0] += 1
    block(f'{w}_desk', 'furniture', [('desk_top', None), ('desk_leg_w', WC), ('desk_leg_e', EC)], tex, rec_wood(w), h='x', hard=2,
          boxes={'d': [[0, 14, 0, 16, 16, 16]]}); _i[0] += 1
    block(f'{w}_covered_desk', 'furniture', [('desk_top', None), ('cdesk_back', None), ('cdesk_side_w', WC), ('cdesk_side_e', EC)], tex,
          rec_wood(w), h='x', hard=2, boxes={'d': [[0, 14, 0, 16, 16, 16], [0, 0, 14, 16, 14, 16]]}); _i[0] += 1
    block(f'{w}_modern_desk', 'furniture', [('desk_top', None), ('mdesk_leg_w', WC), ('mdesk_leg_e', EC)], dict(tex, b=log(w)), rec_wood(w),
          h='x', hard=2, boxes={'d': [[0, 14, 0, 16, 16, 16]]}); _i[0] += 1
    for n, (front_t, st) in {'counter': ('counter_plain', 0), 'drawer_counter': ('counter_drawer', 9),
                             'double_drawer_counter': ('counter_2drawer', 18), 'cupboard_counter': ('counter_doors', 18)}.items():
        fl = {'store': st} if st else {}
        block(f'{w}_{n}', 'furniture', [('counter_body', None), (front_t, None)], tex, rec_wood(w), h='x', hard=2, topSolid=True,
              boxes={'d': [[0, 0, 0, 16, 16, 16]]}, **fl); _i[0] += 1
    block(f'{w}_kitchen_sink', 'furniture', [('sink', None)], tex, rec_wood(w), sink=True, hard=2, boxes={'d': [[0, 0, 0, 16, 16, 16]]}); _i[0] += 1
    for n, (tp, st) in WARDROBES.items():
        block(f'{w}_{n}', 'furniture', [('wardrobe_body', None), (tp, None), ('wardrobe_crown', {'v': 'single|neg'}),
                                         ('wardrobe_plinth', {'v': 'single|pos'})], tex, rec_wood(w), v=True, store=st, hard=2,
              boxes={'d': [[0, 0, 0, 16, 16, 16]]}); _i[0] += 1
    _i[0] = 0

# couches (join into sofas) and chaises, 16 colours
tpl('couch_mid', [box(0, 0, 1, 16, 3, 15, 'b'), box(0, 3, 1, 16, 7, 14, 'c'), box(0, 7, 11, 16, 15, 15, 'c')])
tpl('couch_arm_w', [box(0, 3, 1, 2.5, 10.5, 15, 'c'), box(0.5, 0, 1.5, 2, 1, 3, 'b')])
tpl('couch_arm_e', mirror_x(TPL['couch_arm_w']))
tpl('chaise_mid', [box(0, 0, 1, 16, 3, 15, 'b'), box(0, 3, 1, 16, 7, 15, 'c')])
tpl('chaise_back_w', [box(0, 7, 1, 4, 14, 15, 'c'), box(4, 7, 1, 6, 10, 15, 'c')])
tpl('chaise_end_e', [box(14, 3, 1, 16, 9, 15, 'c')])
for i, c in enumerate(COLORS):
    tex = {'b': planks('dark_oak'), 'c': wool(c), 'particle': wool(c)}
    block(f'{c}_couch', 'furniture', [('couch_mid', None), ('couch_arm_w', WC), ('couch_arm_e', EC)], tex,
          (['W  ', 'WWW', 'S S'], {'W': I_wool(c), 'S': I_slab('dark_oak')}, 2), h='x', seat=0.25, sound='cloth', hard=1,
          boxes={'d': [[0, 0, 1, 16, 7, 15], [0, 0, 11, 16, 15, 15]]})
    block(f'{c}_chaise', 'furniture', [('chaise_mid', None), ('chaise_back_w', WC), ('chaise_end_e', EC)], tex,
          (['WWW', 'S S'], {'W': I_wool(c), 'S': I_slab('dark_oak')}, 2), h='x', seat=0.25, sound='cloth', hard=1,
          boxes={'d': [[0, 0, 1, 16, 7, 15]]})
