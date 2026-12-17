"""Our own procedural pixel art (16x16, vanilla-like palette shading). Nothing here is copied from any mod."""
import os, random, math
from PIL import Image

OUT = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'resources', 'assets', 'craftsman', 'textures')
WOODC = {'oak': (162, 130, 78), 'spruce': (114, 84, 48), 'birch': (196, 179, 123), 'jungle': (160, 115, 80),
         'acacia': (168, 90, 50), 'dark_oak': (66, 43, 20)}
DYE = {'white': (233, 236, 236), 'orange': (240, 118, 19), 'magenta': (189, 68, 179), 'light_blue': (58, 175, 217),
       'yellow': (248, 197, 39), 'lime': (112, 185, 25), 'pink': (237, 141, 172), 'gray': (62, 68, 71),
       'light_gray': (142, 142, 134), 'cyan': (21, 137, 145), 'purple': (121, 42, 172), 'blue': (53, 57, 157),
       'brown': (114, 71, 40), 'green': (84, 109, 27), 'red': (160, 39, 34), 'black': (29, 29, 33)}
DONE = set()


def sh(c, f):
    return tuple(max(0, min(255, int(x * f))) for x in c[:3]) + ((c[3],) if len(c) > 3 else (255,))


def new(w=16, h=16, fill=(0, 0, 0, 0)): return Image.new('RGBA', (w, h), fill)


def save(img, name, sub='blocks'):
    p = os.path.join(OUT, sub, name + '.png')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)
    DONE.add(name)


def noise(img, base, amt=0.08, seed=0, box=None):
    r = random.Random(seed)
    x0, y0, x1, y1 = box or (0, 0, img.width, img.height)
    for y in range(y0, y1):
        for x in range(x0, x1):
            img.putpixel((x, y), sh(base, 1 + r.uniform(-amt, amt)))


def rect(img, x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(img.height, y1)):
        for x in range(max(0, x0), min(img.width, x1)):
            img.putpixel((x, y), c if len(c) == 4 else c + (255,))


# ---------------------------------------------------------------- roofs
def shingles(name, base, seed):
    r = random.Random(seed)
    img = new()
    for row in range(4):
        off = 2 if row % 2 else 0
        for col in range(-1, 5):
            x0 = col * 4 + off
            f = r.uniform(0.85, 1.12)
            for y in range(row * 4, row * 4 + 4):
                for x in range(x0, x0 + 4):
                    if 0 <= x < 16:
                        k = f * (0.78 if y == row * 4 + 3 else 1.0) * (0.9 if x == x0 else 1.0) * r.uniform(0.95, 1.05)
                        img.putpixel((x, y), sh(base, k))
    save(img, name)


def rooftiles(name, base, seed):
    r = random.Random(seed)
    img = new()
    for row in range(4):
        off = 2 if row % 2 else 0
        for col in range(-1, 5):
            x0 = col * 4 + off
            f = r.uniform(0.9, 1.1)
            for y in range(4):
                for x in range(4):
                    px, py = x0 + x, row * 4 + y
                    if not 0 <= px < 16: continue
                    edge = (y == 3 and x in (1, 2)) or (y == 2 and x in (0, 3))
                    k = f * (0.7 if edge else (1.15 if y == 0 and x in (1, 2) else 1.0))
                    img.putpixel((px, py), sh(base, k))
    save(img, name)


def thatch():
    r = random.Random(7)
    img = new()
    for x in range(16):
        for y in range(16):
            b = (196, 160, 72) if (x + r.randint(0, 1)) % 3 else (160, 122, 48)
            img.putpixel((x, y), sh(b, r.uniform(0.85, 1.1) * (0.8 if y % 8 == 7 else 1)))
    save(img, 'thatch')


def glass(name, frame=(205, 225, 230), streak=(255, 255, 255, 170)):
    img = new()
    for i in range(16):
        img.putpixel((i, 0), frame + (255,)); img.putpixel((i, 15), sh(frame, 0.8))
        img.putpixel((0, i), frame + (255,)); img.putpixel((15, i), sh(frame, 0.8))
    for i in range(3):
        img.putpixel((4 + i, 6 - i), (255, 255, 255, 255)); img.putpixel((9 + i, 12 - i), (235, 245, 250, 255))
    save(img, name)


def awning(c):
    img = new()
    for x in range(16):
        for y in range(16):
            col = DYE[c] if (y // 4) % 2 == 0 else DYE['white']
            img.putpixel((x, y), sh(col, 0.95 + 0.05 * ((x + y) % 2) - (0.1 if y % 4 == 3 else 0)))
    save(img, f'awning_{c}')


def roofs():
    for i, (w, c) in enumerate(WOODC.items()): shingles(f'shingles_{w}', c, i)
    for i, (c, rgb) in enumerate(DYE.items()):
        rooftiles(f'rooftile_{c}', rgb, 40 + i)
        awning(c)
    thatch()
    glass('roof_glass')



# ---------------------------------------------------------------- windows
def windows():
    img = new()   # clear pane with soft glints, no border (windows merge)
    for i in range(4):
        img.putpixel((3 + i, 7 - i), (255, 255, 255, 200)); img.putpixel((10 + i, 13 - i), (230, 245, 252, 180))
    img.putpixel((12, 3), (255, 255, 255, 160))
    save(img, 'window_glass')
    img = new(); noise(img, (58, 60, 64), 0.12, 3)
    for i in range(16): img.putpixel((i, 0), (82, 85, 90, 255)); img.putpixel((0, i), (82, 85, 90, 255))
    save(img, 'metal_frame')
    # leaded diamond glass (gothic): lead lines on diagonals, tinted cells
    img = new()
    r = random.Random(5)
    cols = [(120, 160, 200, 150), (170, 200, 140, 150), (210, 190, 120, 150), (180, 140, 190, 150)]
    for y in range(16):
        for x in range(16):
            if (x + y) % 8 == 0 or (x - y) % 8 == 0: img.putpixel((x, y), (50, 50, 55, 255))
            else: img.putpixel((x, y), cols[((x + y) // 8 + (x - y) // 8) % 4])
    save(img, 'gothic_glass')
    for k, (c, rgb) in enumerate(DYE.items()):
        img = new(); r = random.Random(100 + k)
        for y in range(16):
            for x in range(16):
                if x % 8 == 0 or y % 8 == 0 or (x + y) % 8 == 0 and False: img.putpixel((x, y), (40, 40, 44, 255))
                else:
                    cell = (x // 8 + 2 * (y // 8))
                    f = [1.15, 0.85, 0.95, 1.05][cell] * r.uniform(0.96, 1.04)
                    img.putpixel((x, y), sh(rgb, f)[:3] + (170,))
        for y in range(16):
            for x in range(16):
                if (x % 8) + (y % 8) == 7: img.putpixel((x, y), (40, 40, 44, 255))
        save(img, f'mosaic_{c}')
    img = new()
    for y in range(16):
        for x in range(16):
            img.putpixel((x, y), (30, 36, 44, 215 if (x + y) % 7 else 235))
    for i in range(16): img.putpixel((i, 0), (70, 75, 82, 255)); img.putpixel((0, i), (70, 75, 82, 255))
    save(img, 'one_way_glass')


# ---------------------------------------------------------------- helpers for icons
def sprite(rows, pal, w=16, h=16, bg=(0, 0, 0, 0)):
    img = new(w, h, bg)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in pal: img.putpixel((x, y), pal[ch] if len(pal[ch]) == 4 else pal[ch] + (255,))
    return img


def disc(img, cx, cy, r, c, shade=True):
    for y in range(img.height):
        for x in range(img.width):
            d = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
            if d <= r:
                f = 1.0 if not shade else 1.15 - 0.35 * ((x - cx + y - cy) / (2 * r) + 0.5)
                img.putpixel((x, y), sh(c, f))


def star(img, cx, cy, r, c):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    from PIL import ImageDraw
    ImageDraw.Draw(img).polygon(pts, fill=c + (255,))


# ---------------------------------------------------------------- lights / bridges / furniture
def misc():
    img = new(); noise(img, (255, 214, 120), 0.06, 11)
    for i in range(16): img.putpixel((i, 0), (255, 240, 190, 255)); img.putpixel((0, i), (255, 240, 190, 255))
    save(img, 'lantern_glow')
    img = new(); noise(img, (220, 60, 40), 0.08, 12); save(img, 'lantern_red')
    img = new()
    for y in range(16):
        for x in range(16):
            t = y / 15
            c = (255, int(240 - 140 * t), int(120 - 110 * t))
            if abs(x - 7.5) < 7 - 3 * (1 - t): img.putpixel((x, y), c + (255,))
    save(img, 'flame')
    img = new(); noise(img, (238, 232, 214), 0.04, 13); save(img, 'candle')
    img = new()
    r = random.Random(14)
    for y in range(16):
        for x in range(16):
            b = (150, 120, 75) if (x + y // 2) % 4 < 2 else (120, 92, 55)
            img.putpixel((x, y), sh(b, r.uniform(0.9, 1.1)))
    save(img, 'rope')
    for k, (c, rgb) in enumerate(DYE.items()):
        img = new(); r = random.Random(200 + k)
        paper = tuple(int(0.55 * a + 0.45 * 250) for a in rgb)
        for y in range(16):
            for x in range(16):
                f = 0.82 if y % 4 == 0 else 1.0
                img.putpixel((x, y), sh(paper, f * r.uniform(0.97, 1.03)))
        save(img, f'paper_{c}')
    # books: coloured spines on a dark back
    img = new((40, 28, 18, 255) and 16, 16)
    img = new(16, 16, (40, 28, 18, 255))
    r = random.Random(15)
    x = 0
    spines = [(150, 40, 40), (40, 70, 140), (50, 110, 50), (160, 120, 50), (100, 50, 120), (60, 60, 60), (170, 150, 110)]
    while x < 16:
        w = r.choice([1, 2, 2, 3]); c = r.choice(spines); top = r.randint(0, 4)
        for xx in range(x, min(16, x + w)):
            for y in range(top, 16):
                img.putpixel((xx, y), sh(c, 0.8 if xx == x else (1.0 if y not in (top + 2, 13) else 1.3)))
        x += w
    save(img, 'books')


# ---------------------------------------------------------------- holidays
def holidays():
    r = random.Random(30)
    for name, base, snow in (('pine', (36, 92, 46), False), ('pine_snowy', (36, 92, 46), True)):
        img = new()
        for y in range(16):
            for x in range(16):
                c = sh(base, r.uniform(0.7, 1.25))
                if snow and (y % 5 == 0 or r.random() < 0.18): c = sh((240, 245, 250), r.uniform(0.93, 1.02))
                img.putpixel((x, y), c)
        save(img, name)
    for k, c in enumerate(['red', 'green', 'blue', 'yellow', 'purple', 'cyan', 'magenta', 'white']):
        img = new(); noise(img, DYE[c], 0.04, 300 + k)
        rib = DYE['yellow'] if c not in ('yellow',) else DYE['red']
        for i in range(16):
            for d in (7, 8):
                img.putpixel((d, i), sh(rib, 1.0 if d == 7 else 0.85)); img.putpixel((i, d), sh(rib, 1.0 if d == 7 else 0.85))
        for (x, y) in ((3, 3), (12, 12), (12, 3), (3, 12)): img.putpixel((x, y), sh(DYE[c], 1.25))
        save(img, f'present_{c}')
    for c in ['red', 'green', 'blue', 'purple']:
        img = new()
        for y in range(16):
            for x in range(16):
                img.putpixel((x, y), sh(DYE[c] if ((x + y) // 3) % 2 == 0 else (245, 245, 245), 1.0 - 0.05 * (x % 2)))
        save(img, f'candy_{c}')
    # doormats: border + simple motif
    mot = {'tree': ((60, 120, 50), 'tree'), 'sock': ((190, 40, 40), 'sock'), 'reindeer': ((130, 90, 50), 'dot'), 'present': ((60, 80, 180), 'box'),
           'pumpkin': ((235, 130, 30), 'dot'), 'ghost': ((240, 240, 240), 'dot'), 'bat': ((30, 30, 30), 'bat'), 'welcome': ((210, 170, 60), 'stripe')}
    for n, (c, m) in mot.items():
        img = new(); noise(img, (176, 140, 92), 0.08, hash(n) % 999)
        for i in range(16):
            for b in (0, 15): img.putpixel((i, b), (110, 80, 50, 255)); img.putpixel((b, i), (110, 80, 50, 255))
        if m == 'tree':
            for y in range(4, 12):
                for x in range(8 - (y - 3) // 2, 8 + (y - 3) // 2 + 1): img.putpixel((x, y), c + (255,))
            rect(img, 7, 12, 9, 14, (100, 70, 40))
        elif m == 'sock': rect(img, 6, 3, 9, 10, c); rect(img, 6, 10, 12, 13, c); rect(img, 6, 3, 9, 5, (240, 240, 240))
        elif m == 'box': rect(img, 4, 5, 12, 12, c); rect(img, 7, 5, 9, 12, (230, 200, 60)); rect(img, 4, 8, 12, 9, (230, 200, 60))
        elif m == 'bat': rect(img, 3, 7, 13, 9, c); rect(img, 6, 6, 10, 10, c); rect(img, 3, 9, 5, 10, c); rect(img, 11, 9, 13, 10, c)
        elif m == 'stripe':
            for x in range(3, 13, 2): rect(img, x, 6, x + 1, 10, c)
        else: disc(img, 8, 8, 4, c)
        save(img, f'doormat_{n}')
    # pumpkin faces (dark carve) + lit versions
    FACES = {
        'smile': ['................', '................', '................', '...##......##...', '...###....###...', '................', '.......##.......',
                  '................', '..#..........#..', '..##........##..', '...##########...', '....########....', '................', '................', '................', '................'],
        'shocked': ['................', '................', '...###....###...', '...#.#....#.#...', '...###....###...', '................', '................',
                    '......####......', '.....######.....', '.....##..##.....', '.....######.....', '......####......', '................', '................', '................', '................'],
        'screaming': ['................', '................', '..##........##..', '...##......##...', '....#......#....', '................', '.....######.....',
                      '....########....', '....#.####.#....', '....########....', '....#.####.#....', '.....######.....', '................', '................', '................', '................'],
        'friendly': ['................', '................', '................', '....#......#....', '...###....###...', '................', '................',
                     '................', '...#........#...', '....########....', '.....######.....', '................', '................', '................', '................', '................'],
        'evil': ['................', '................', '..#..........#..', '..###......###..', '...###....###...', '................', '.......##.......',
                 '................', '..#.#.#..#.#.#..', '..############..', '...#.#.##.#.#...', '................', '................', '................', '................', '................']}
    for n, rows in FACES.items():
        for lit in (False, True):
            img = new(); noise(img, (227, 144, 29), 0.05, 400)
            for x in range(0, 16, 4):
                for y in range(16): img.putpixel((x, y), sh((227, 144, 29), 0.82))
            for y, row in enumerate(rows):
                for x, ch in enumerate(row):
                    if ch == '#': img.putpixel((x, y), (255, 226, 90, 255) if lit else (52, 28, 8, 255))
            save(img, f'pumpkin_{n}' + ('_lit' if lit else ''))
    # cobwebs
    for k, n in enumerate(['half', 'cornered', 'triangle', 'pyramid', 'hanging', 'spooky', 'chaotic', 'outlined']):
        img = new(); rr = random.Random(500 + k); W = (235, 235, 240, 255)
        from PIL import ImageDraw
        d = ImageDraw.Draw(img)
        cx, cy = {'half': (8, 0), 'cornered': (0, 0), 'triangle': (0, 15), 'pyramid': (8, 15), 'hanging': (8, 0)}.get(n, (8, 8))
        for i in range(8):
            a = i * math.pi / 4 + (rr.uniform(-0.3, 0.3) if n == 'chaotic' else 0)
            d.line([(cx, cy), (cx + 22 * math.cos(a), cy + 22 * math.sin(a))], fill=W)
        for rad in (3, 6, 9, 12):
            pts = [(cx + rad * math.cos(i * math.pi / 4), cy + rad * math.sin(i * math.pi / 4)) for i in range(9)]
            d.line(pts, fill=W)
        if n == 'outlined': d.rectangle([0, 0, 15, 15], outline=W)
        if n == 'spooky': disc(img, 11, 11, 2, (20, 20, 20)); img.putpixel((10, 10), (200, 0, 0, 255))
        if n == 'hanging': d.line([(8, 0), (8, 15)], fill=W); disc(img, 8, 13, 1.6, (30, 30, 30))
        if n == 'half':
            for y in range(9, 16):
                for x in range(16): img.putpixel((x, y), (0, 0, 0, 0))
        save(img, f'web_{n}')
    img = new(); noise(img, (238, 240, 245), 0.03, 600); save(img, 'ghost')
    for n, rows in {'ghost_face': ['...##..##...', '...##..##...', '............', '....####....', '....####....'],
                    'haunting_ghost_face': ['..##....##..', '...##..##...', '............', '...######...', '...#.##.#...'],
                    'happy_ghost_face': ['...##..##...', '...##..##...', '............', '...#....#...', '....####....']}.items():
        img = new(); noise(img, (238, 240, 245), 0.03, 601)
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch == '#': img.putpixel((x + 2, y + 4), (25, 25, 30, 255))
        save(img, n)
    img = new(); noise(img, (226, 222, 205), 0.04, 602)
    rect(img, 4, 5, 7, 8, (30, 28, 24)); rect(img, 9, 5, 12, 8, (30, 28, 24)); rect(img, 7, 9, 9, 11, (60, 55, 48))
    for x in range(4, 12, 2): rect(img, x, 12, x + 1, 14, (60, 55, 48))
    save(img, 'skull_face')
    img = new(); noise(img, (90, 190, 60), 0.12, 603); save(img, 'brew')
    # balloon faces
    for n, (bg, fg) in {'face_santa': ((200, 40, 40), (250, 250, 250)), 'face_pumpkin': ((227, 144, 29), (52, 28, 8)), 'face_ghost': ((238, 240, 245), (25, 25, 30)),
                        'face_skeleton': ((226, 222, 205), (30, 28, 24)), 'face_candy': ((200, 40, 40), (250, 250, 250))}.items():
        img = new(); noise(img, bg, 0.04, 604)
        if n == 'face_candy':
            for y in range(16):
                for x in range(16):
                    if ((x + y) // 3) % 2: img.putpixel((x, y), fg + (255,))
        else:
            rect(img, 4, 5, 6, 7, fg if n != 'face_santa' else (30, 30, 30)); rect(img, 10, 5, 12, 7, fg if n != 'face_santa' else (30, 30, 30))
            rect(img, 4, 10, 12, 11 if n != 'face_santa' else 16, fg)
        save(img, n)
    # wall decorations
    from PIL import ImageDraw
    def deco(n, f):
        img = new(); f(img, ImageDraw.Draw(img)); save(img, f'deco_{n}')
    Y, R, G, Wt, B = (250, 205, 50), (200, 40, 40), (50, 140, 60), (245, 245, 245), (30, 30, 34)
    deco('star', lambda i, d: star(i, 8, 8.5, 7.5, Y))
    deco('stars', lambda i, d: (star(i, 5, 5, 4, Y), star(i, 11, 11, 4.5, Y), star(i, 12, 3, 2.5, Wt)))
    deco('santa_hat', lambda i, d: (d.polygon([(2, 13), (13, 13), (11, 3), (6, 5)], fill=R + (255,)), d.rectangle([1, 12, 14, 14], fill=Wt + (255,)), disc(i, 12, 3, 1.8, Wt, False)))
    deco('present', lambda i, d: (d.rectangle([2, 5, 13, 14], fill=(60, 90, 190, 255)), d.rectangle([7, 5, 8, 14], fill=Y + (255,)), d.rectangle([2, 8, 13, 9], fill=Y + (255,)),
                                  d.ellipse([4, 1, 8, 5], outline=Y + (255,)), d.ellipse([8, 1, 12, 5], outline=Y + (255,))))
    deco('stocking', lambda i, d: (d.rectangle([5, 2, 9, 11], fill=R + (255,)), d.rectangle([5, 9, 13, 13], fill=R + (255,)), d.rectangle([4, 1, 10, 3], fill=Wt + (255,))))
    deco('ornament', lambda i, d: (disc(i, 8, 9, 5.5, (200, 50, 170)), d.rectangle([7, 2, 8, 3], fill=Y + (255,)), d.line([(3, 9), (13, 9)], fill=Y + (255,))))
    deco('bell', lambda i, d: (d.polygon([(4, 12), (12, 12), (10, 5), (6, 5)], fill=(230, 180, 40, 255)), d.rectangle([3, 12, 12, 13], fill=(200, 150, 30, 255)), d.rectangle([7, 13, 8, 14], fill=(160, 110, 20, 255)),
                                   d.rectangle([7, 2, 8, 4], fill=R + (255,))))
    deco('candy_cane', lambda i, d: [d.line([(6, 15), (6, 5), (7, 3), (9, 2), (11, 3), (12, 5)], fill=(R if k % 2 == 0 else Wt) + (255,), width=2) for k in range(1)])
    deco('snowflake', lambda i, d: [d.line([(8 - 7 * math.cos(a), 8 - 7 * math.sin(a)), (8 + 7 * math.cos(a), 8 + 7 * math.sin(a))], fill=(200, 230, 255, 255)) for a in (0, math.pi / 3, 2 * math.pi / 3)])
    deco('ghost', lambda i, d: (d.ellipse([3, 2, 12, 11], fill=Wt + (255,)), d.rectangle([3, 7, 12, 14], fill=Wt + (255,)), d.rectangle([5, 5, 6, 7], fill=B + (255,)), d.rectangle([9, 5, 10, 7], fill=B + (255,))))
    deco('bat', lambda i, d: (d.polygon([(1, 6), (6, 7), (8, 5), (10, 7), (15, 6), (12, 11), (8, 9), (4, 11)], fill=B + (255,)), i.putpixel((7, 7), R + (255,)), i.putpixel((9, 7), R + (255,))))
    deco('pumpkin', lambda i, d: (d.ellipse([2, 4, 14, 14], fill=(227, 144, 29, 255)), d.rectangle([7, 2, 8, 4], fill=G + (255,)), d.polygon([(5, 8), (7, 8), (6, 6)], fill=B + (255,)),
                                  d.polygon([(9, 8), (11, 8), (10, 6)], fill=B + (255,)), d.line([(5, 11), (11, 11)], fill=B + (255,))))
    deco('spider', lambda i, d: (d.line([(8, 0), (8, 6)], fill=Wt + (255,)), disc(i, 8, 9, 3, B, False), [d.line([(8, 9), (8 + s * 6, 9 + k)], fill=B + (255,)) for s in (-1, 1) for k in (-3, 0, 3)]))
    deco('witch_hat', lambda i, d: (d.polygon([(4, 12), (12, 12), (9, 2)], fill=B + (255,)), d.rectangle([1, 12, 14, 13], fill=B + (255,)), d.rectangle([5, 10, 11, 11], fill=(120, 50, 170, 255))))
    deco('cat', lambda i, d: (d.ellipse([4, 7, 12, 15], fill=B + (255,)), d.ellipse([5, 2, 11, 8], fill=B + (255,)), d.polygon([(5, 4), (6, 0), (7, 3)], fill=B + (255,)),
                              d.polygon([(9, 3), (10, 0), (11, 4)], fill=B + (255,)), i.putpixel((7, 5), Y + (255,)), i.putpixel((9, 5), Y + (255,)), d.line([(12, 13), (15, 9)], fill=B + (255,))))
    for k, (n, cols) in enumerate({'orange': [(214, 110, 30)], 'red': [(170, 40, 30)], 'yellow': [(225, 180, 40)], 'brown': [(130, 80, 40)],
                                   'mixed': [(214, 110, 30), (170, 40, 30), (225, 180, 40)]}.items()):
        img = new(); rr = random.Random(700 + k)
        for y in range(16):
            for x in range(16):
                if rr.random() < 0.12: continue
                img.putpixel((x, y), sh(rr.choice(cols), rr.uniform(0.7, 1.2)))
        save(img, f'leaves_{n}')
