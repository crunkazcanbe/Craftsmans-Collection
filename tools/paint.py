"""Our own procedural pixel-art paintings (vanilla-like 16 px per block). Returns [[name, wPx, hPx], ...]."""
import os, random, math
from PIL import Image, ImageDraw
from art import OUT, sh, noise, new

SKIES = {'day': [(110, 170, 235), (180, 215, 245)], 'sunset': [(70, 60, 130), (240, 130, 80), (250, 200, 110)],
         'night': [(10, 14, 40), (40, 50, 100)], 'dawn': [(150, 170, 220), (250, 210, 180)], 'storm': [(60, 66, 80), (120, 125, 135)]}


def grad(img, cols, h):
    for y in range(h):
        t = y / max(1, h - 1) * (len(cols) - 1)
        i = min(int(t), len(cols) - 2); f = t - i
        c = tuple(int(cols[i][k] * (1 - f) + cols[i + 1][k] * f) for k in range(3))
        for x in range(img.width): img.putpixel((x, y), c + (255,))


def ridge(r, w, base, amp, rough=0.55):
    pts = [base + r.uniform(-amp, amp) for _ in range(w + 1)]
    step = max(1, w // 4)
    for _ in range(3):
        pts = [pts[i] + r.uniform(-amp * rough, amp * rough) * 0.5 for i in range(len(pts))]
    # smooth
    for _ in range(2): pts = [(pts[max(0, i - 1)] + pts[i] + pts[min(len(pts) - 1, i + 1)]) / 3 for i in range(len(pts))]
    return pts


def fill_under(img, pts, col, r, var=0.06, snow=None):
    for x in range(img.width):
        top = int(pts[x])
        for y in range(max(0, top), img.height):
            c = sh(col, r.uniform(1 - var, 1 + var) * (1 - 0.15 * (y - top) / max(1, img.height)))
            if snow and y - top < snow: c = sh((240, 244, 250), r.uniform(0.95, 1.02))
            img.putpixel((x, y), c)


def tree(d, x, y, h, col, kind):
    if kind == 'pine':
        for k in range(h):
            wdt = max(0, (k * 2) // 3)
            d.line([(x - wdt, y - h + k), (x + wdt, y - h + k)], fill=col)
        d.line([(x, y - 1), (x, y)], fill=(80, 55, 30))
    else:
        d.line([(x, y - h // 2), (x, y)], fill=(90, 60, 35))
        d.ellipse([x - h // 3, y - h, x + h // 3, y - h // 3], fill=col)


def scene(name, w, h, seed, kind):
    r = random.Random(seed)
    img = new(w, h)
    d = ImageDraw.Draw(img)
    sky = r.choice(list(SKIES)) if kind not in ('night', 'sea_sunset') else ('night' if kind == 'night' else 'sunset')
    grad(img, SKIES[sky], h)
    horizon = int(h * r.uniform(0.45, 0.65))
    if sky == 'night':
        for _ in range(w * h // 30): img.putpixel((r.randrange(w), r.randrange(horizon)), (255, 255, 230, 255))
        d.ellipse([w * 0.7, h * 0.12, w * 0.7 + h * 0.16, h * 0.28], fill=(240, 240, 210))
    elif sky in ('sunset', 'dawn', 'day'):
        cx, cy, rad = r.uniform(0.2, 0.8) * w, horizon * r.uniform(0.35, 0.8), max(2, h * 0.09)
        d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=(255, 235, 150) if sky != 'sunset' else (255, 180, 90))
    for _ in range(r.randint(0, 3) if sky != 'night' else 0):
        cx, cy = r.uniform(0, w), r.uniform(1, horizon * 0.6)
        for k in range(3): d.ellipse([cx + k * 3 - 4, cy - 2 + (k % 2), cx + k * 3 + 2, cy + 2], fill=(245, 245, 250) if sky != 'storm' else (90, 95, 105))
    if kind in ('mountains', 'night', 'lake'):
        fill_under(img, ridge(r, w, horizon - h * 0.25, h * 0.15), (110, 115, 135), r, 0.05, snow=max(1, h // 14))
        fill_under(img, ridge(r, w, horizon - h * 0.08, h * 0.06), (70, 100, 80), r)
    if kind in ('sea', 'sea_sunset', 'lake', 'island'):
        for y in range(horizon, h):
            for x in range(w):
                base = (40, 90, 160) if kind != 'lake' else (60, 110, 150)
                c = sh(base, 0.9 + 0.25 * (y - horizon) / h + (0.15 if r.random() < 0.05 else 0))
                img.putpixel((x, y), c)
        if kind == 'island':
            cx = r.uniform(0.3, 0.7) * w
            d.ellipse([cx - w * 0.18, horizon - h * 0.05, cx + w * 0.18, horizon + h * 0.08], fill=(220, 200, 140))
            tree(d, int(cx), int(horizon - h * 0.02), max(4, h // 5), (50, 130, 60), 'round')
        if kind == 'sea_sunset':
            for y in range(horizon, h, 2): d.line([(w * 0.4, y), (w * 0.6, y)], fill=(250, 170, 90))
    if kind in ('meadow', 'forest', 'village', 'desert', 'snow', 'flowers'):
        col = {'desert': (220, 195, 130), 'snow': (235, 240, 248)}.get(kind, (90, 150, 70))
        fill_under(img, ridge(r, w, horizon, h * 0.05), col, r, 0.05)
        if kind in ('forest', 'snow', 'meadow'):
            for _ in range(w // 3 if kind == 'forest' else w // 8):
                x = r.randrange(w); y = int(horizon + r.uniform(0, h - horizon - 1))
                tree(d, x, y, max(4, int(h * r.uniform(0.15, 0.3))), (40, 100, 50) if kind != 'snow' else (50, 90, 70), 'pine' if kind != 'meadow' else 'round')
        if kind == 'desert':
            for _ in range(max(1, w // 12)):
                x, y = r.randrange(2, w - 2), int(horizon + r.uniform(1, (h - horizon) / 2))
                d.rectangle([x, y - h // 6, x + 1, y], fill=(60, 140, 60)); d.rectangle([x - 2, y - h // 9, x - 1, y - h // 12], fill=(60, 140, 60))
        if kind == 'village':
            for _ in range(max(1, w // 10)):
                x, y = r.randrange(0, w - 6), int(horizon + r.uniform(0, (h - horizon) / 3))
                bw = r.randint(5, 8)
                d.rectangle([x, y - 5, x + bw, y], fill=(200, 180, 140)); d.polygon([(x - 1, y - 5), (x + bw + 1, y - 5), (x + bw // 2, y - 9)], fill=(150, 60, 40))
                d.rectangle([x + 2, y - 3, x + 3, y], fill=(90, 60, 40))
        if kind in ('flowers', 'meadow'):
            for _ in range(w * 2):
                x, y = r.randrange(w), r.randrange(horizon + 1, h)
                img.putpixel((x, y), r.choice([(230, 60, 60), (250, 220, 60), (240, 240, 240), (180, 90, 220)]) + (255,))
    if kind == 'still_life':
        grad(img, [(80, 60, 50), (50, 38, 30)], h)
        d.rectangle([0, int(h * 0.7), w, h], fill=(120, 80, 50))
        d.ellipse([w * 0.3, h * 0.35, w * 0.7, h * 0.75], fill=(70, 110, 160))
        for k in range(5):
            x = w * 0.5 + r.uniform(-w * 0.2, w * 0.2); y = h * 0.25 + r.uniform(-h * 0.1, h * 0.05)
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=r.choice([(220, 60, 60), (240, 200, 60), (240, 240, 240)]))
            d.line([(x, y), (w * 0.5, h * 0.4)], fill=(60, 120, 50))
    if kind == 'abstract':
        cols = [(200, 60, 60), (60, 90, 190), (240, 200, 60), (240, 240, 230), (30, 30, 30)]
        for _ in range(6):
            x0, y0 = r.randrange(w), r.randrange(h)
            d.rectangle([x0, y0, x0 + r.randint(2, w // 2), y0 + r.randint(2, h // 2)], fill=r.choice(cols))
        for _ in range(3): d.line([(r.randrange(w), 0), (r.randrange(w), h)], fill=(20, 20, 20))
    if kind == 'portrait':
        grad(img, [(60, 80, 70), (30, 40, 36)], h)
        cx = w / 2
        d.ellipse([cx - w * 0.22, h * 0.15, cx + w * 0.22, h * 0.55], fill=(220, 180, 140))
        d.rectangle([cx - w * 0.35, h * 0.6, cx + w * 0.35, h], fill=r.choice([(120, 40, 50), (40, 60, 120), (50, 90, 50)]))
        d.rectangle([cx - w * 0.24, h * 0.12, cx + w * 0.24, h * 0.22], fill=r.choice([(60, 40, 20), (200, 170, 80), (30, 30, 30)]))
        img.putpixel((int(cx - w * 0.09), int(h * 0.33)), (30, 30, 30, 255)); img.putpixel((int(cx + w * 0.08), int(h * 0.33)), (30, 30, 30, 255))
        d.line([(cx - w * 0.06, h * 0.45), (cx + w * 0.06, h * 0.45)], fill=(150, 70, 60))
    # frame
    for x in range(w):
        img.putpixel((x, 0), (70, 50, 30, 255)); img.putpixel((x, h - 1), (60, 42, 25, 255))
    for y in range(h):
        img.putpixel((0, y), (70, 50, 30, 255)); img.putpixel((w - 1, y), (60, 42, 25, 255))
    p = os.path.join(OUT, 'painting', name + '.png')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)
    return [name, w, h]


PLAN = [  # (kind, w blocks, h blocks, count)
    ('meadow', 1, 1, 2), ('flowers', 1, 1, 2), ('still_life', 1, 1, 2), ('abstract', 1, 1, 2),
    ('sea', 2, 1, 2), ('forest', 2, 1, 2), ('village', 2, 1, 2), ('desert', 2, 1, 1), ('sea_sunset', 2, 1, 1),
    ('portrait', 1, 2, 3), ('forest', 1, 2, 2), ('mountains', 1, 2, 1),
    ('mountains', 2, 2, 2), ('lake', 2, 2, 2), ('island', 2, 2, 1), ('night', 2, 2, 1), ('snow', 2, 2, 1), ('still_life', 2, 2, 1),
    ('mountains', 3, 2, 1), ('village', 3, 2, 1), ('sea_sunset', 3, 2, 1), ('forest', 3, 2, 1),
    ('night', 3, 3, 1), ('lake', 3, 3, 1), ('meadow', 3, 3, 1),
    ('mountains', 4, 2, 1), ('sea', 4, 2, 1), ('village', 4, 2, 1),
    ('abstract', 2, 2, 1), ('portrait', 2, 3, 1),
]


def paintings():
    img = new(); noise(img, (110, 82, 50), 0.08, 1)
    for x in range(0, 16, 4):
        for y in range(16): img.putpixel((x, y), (85, 62, 38, 255))
    p = os.path.join(OUT, 'painting', 'back.png'); os.makedirs(os.path.dirname(p), exist_ok=True); img.save(p)
    out, seed = [], 1000
    for kind, w, h, n in PLAN:
        for i in range(n):
            seed += 7
            out.append(scene(f'{kind}_{w}x{h}_{i + 1}', w * 16, h * 16, seed, kind))
    return out
