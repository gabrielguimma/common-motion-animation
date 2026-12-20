"""Rebuild Common Motion Animations study GIFs and their annotated PNG strips."""

import argparse
import functools
import multiprocessing
import os
import random
import re
from math import atan2, cos, exp, pi, sin, sqrt, tan, tau
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
W, H = 448, 204
B, F, A, V = '#0b1022', '#f3f6ff', '#58def9', '#997aff'
P, G, D, L, M = '#ffac87', '#283753', '#121c36', '#9cafd0', '#526b9e'
pal = [A, V, P, F, '#53e3bc']
T = tau


def read_presets():
    guide = ROOT / 'references/shared-principles/easing-curves.md'
    block = re.search(r'~~~yaml\s+(.*?)~~~', guide.read_text(encoding='utf8'), re.S)
    presets = yaml.safe_load(block[1])['easing_presets']
    keys = ('out', 'in', 'in_out_quart_like', 'out_quart', 'overshoot_out',
            'snappy_out', 'anticipate')
    return [presets[key] for key in keys]


def gallery_index():
    """Read published IDs and captions without accessing the original artwork."""
    entries = {}
    for path in sorted((ROOT / 'examples').glob('*.md')):
        for section in re.split(r'^## ', path.read_text(encoding='utf8'), flags=re.M)[1:]:
            lines = section.splitlines()
            for row in lines:
                match = re.match(r'^\| \*\*(\d{3})\*\* · (.+?) \|', row)
                if not match:
                    continue
                number = int(match[1])
                filename = re.search(r'assets/studies/([a-z0-9-]+)\.gif', row)[1]
                if number in entries or not filename.startswith(f'{number:03d}-'):
                    raise ValueError(f'Duplicate or mismatched ID in {path}: {number}')
                entries[number] = (lines[0], filename, match[2], lines[2])
    if set(entries) != set(range(1, 501)):
        raise ValueError('Expected exactly 500 numbered studies in examples/')
    return entries


curves = read_presets()
entries = gallery_index()


@functools.lru_cache(None)
def font(n, mono=False):
    key = 'CMOTION_MONO' if mono else 'CMOTION_FONT'
    default = 'DejaVuSansMono.ttf' if mono else 'Inter-Bold.ttf'
    if key in os.environ:
        return ImageFont.truetype(os.environ[key], n)
    for name in (default, 'DejaVuSans-Bold.ttf'):
        try:
            return ImageFont.truetype(name, n)
        except OSError:
            continue
    return ImageFont.load_default(size=n)


def txt(d, x, y, s, n=12, c=F, anc='mm', mono=False, mx=800):
    while n > 6 and font(n, mono).getlength(s) > mx:
        n -= 1
    d.text((x, y), s, font=font(n, mono), fill=c, anchor=anc)


def clip(x):
    return min(1, max(0, x))

def ease(x):
    x = clip(x)
    return x * x * (3 - 2 * x)

def bez(i, x):
    """Invert the cubic time coordinate by bisection before sampling progress."""
    a, b, c, d = curves[i]['control_points']

    def z(t, u, v):
        return 3 * t * (1 - t) ** 2 * u + 3 * t * t * (1 - t) * v + t ** 3
    lo, hi = (0, 1)
    for _ in range(20):
        m = (lo + hi) / 2
        if z(m, a, c) < x:
            lo = m
        else:
            hi = m
    return z(m, b, d)

def mix(a, b, u):
    return a + (b - a) * u

def pts(x, y, r, n, m=0, sy=1):
    return [(x + r * cos(m + T * k / n), y + r * sy * sin(m + T * k / n)) for k in range(n)]

def scene(i, v, t):
    """Render a normalized time sample for one topic and one of its five variants."""
    im = Image.new('RGB', (W, H), D)
    d = ImageDraw.Draw(im)

    def dot(x, y, r=8, c=A, h=None):
        h = r if h == None else h
        d.ellipse((x - r, y - h, x + r, y + h), fill=c)

    def line(ps, c=G, w=2):
        d.line(ps, fill=c, width=w, joint='curve')

    def ring(x, y, r, c=A, w=2):
        d.ellipse((x - r, y - r, x + r, y + r), outline=c, width=w)

    def poly(x, y, r, n=4, a=0, c=V):
        d.polygon(pts(x, y, r, n, a), fill=c)
    p = clip((t - 0.06) / 0.8)
    u = ease(p)
    a = t * T
    k = v + 1
    col = pal[v]
    x = 64 + 320 * u
    y = 102

    # Easing presets and shared principles
    if i <= -4:
        e = i + 10
        z = bez(e, p)
        for h in [0, 0.5, 1]:
            line([(44, 158 - 111 * h), (196, 158 - 111 * h)])
            line([(44 + 152 * h, 47), (44 + 152 * h, 158)])
        line([(44, 158), (196, 47)], M)
        line([(44 + j * 1.52, 158 - 111 * bez(e, j / 100)) for j in range(101)], V, 4)
        dot(44 + 152 * p, 158 - 111 * z, 6, F)
        txt(d, 120, 178, 'TIME  →', 10, L, mono=True)
        txt(d, 322, 23, 'p = %+.3f' % z, 12, A, mono=True)
        if v == 0:
            line([(246, 102), (397, 102)], M)
            dot(246 + 151 * z, 102, 12, A)
        if v == 1:
            ring(324, 105, 54, G, 4)
            poly(324, 105, 47, 3, z * 4, A)
            line([(324, 105), (324 + 52 * cos(z * 4), 105 + 52 * sin(z * 4))], F, 3)
        if v == 2:
            ring(324, 105, 48, M)
            dot(324, 105, 10 + 38 * z, V)
            dot(324, 105, 5, F)
        if v == 3:
            for j in range(5):
                zz = bez(e, clip((p - 0.085 * j) / 0.66))
                d.rounded_rectangle((253 + j * 30, 154 - 88 * zz, 272 + j * 30, 173 - 88 * zz), 4, pal[j])
        if v == 4:
            path = lambda q: (244 + 142 * q, 137 - 79 * sin(pi * q))
            line([path(j / 60) for j in range(61)], M)
            dot(*path(z), 10, P)
    elif i == -3:
        q = 26 + v * 9
        z = 100 - q * ease(p / 0.26) + (238 + q) * ease((p - 0.26) / 0.74)
        line([(100, 48), (100, 164)], M)
        line([(338, 48), (338, 164)], M)
        line([(100, 142), (100 - q, 142)], P, 3)
        txt(d, 100, 181, 'PREP', 11, P)
        txt(d, 338, 181, 'TARGET', 11, L)
        poly(z, 101, 23, 3, 0, A)
    elif i == -2:
        f = 6 + v * 2
        z = 1 - (1 - ease((p - 0.82) / 0.18)) * exp(-4.7 * p) * (cos(f * p) + 4.7 / f * sin(f * p))
        line([(308, 20), (308, 185)], P)
        line([(52, 101), (410, 101)])
        for j in range(10):
            h = max(0, p - 0.009 * (10 - j))
            dot(308 - 250 * exp(-4.7 * h) * (cos(f * h) + 4.7 / f * sin(f * h)), 101, j + 1, V)
        dot(58 + 250 * z, 101, 13, A)
    elif i == -1:
        for h in [58, 142]:
            line([(38, h), (410, h)], G)
        xx = 224 - 150 * cos(a)
        dot(xx, 58, 14, F)
        layers = []
        for j in range(12):
            mask = Image.new('L', im.size)
            m = 224 - 150 * cos(a + (j / 11 - 0.5) * T / 40 * k * 0.45)
            ImageDraw.Draw(mask).ellipse((m - 14, 128, m + 14, 156), 255)
            layers.append(np.array(mask))
        im.paste(A, (0, 0, W, H), Image.fromarray(np.mean(layers, 0).astype('uint8')))
    elif i == 0:
        for j in range(5):
            q = ease(sin(a - pi / 2) * 0.5 + 0.5) if v == j else 0
            dot(72 + 76 * j, 101, 20 + 16 * q, A if q > 0.5 else M if j == v else G)
            ring(72 + 76 * j, 101, 25 + 16 * q, V if v == j else G)
            txt(d, 72 + 76 * j, 165, str(j + 1), 11, L)

    # Movement and transforms
    elif i == 1:
        path = lambda q: (65 + 318 * q, 102 + [0, 56, -60, 76, -75][v] * (2 * q - 1))
        line([path(0), path(1)], M)
        for j in range(11):
            dot(*path(ease(j / 10)), 3, V)
        dot(*path(u), 13, A)
    elif i == 2:
        ax, ay = [(224, 102), (143, 102), (305, 102), (224, 42), (143, 162)][v]
        for s in [1, 0.14 + 0.86 * u]:
            d.rounded_rectangle((ax + (143 - ax) * s, ay + (42 - ay) * s, ax + (305 - ax) * s, ay + (162 - ay) * s), 5, outline=M if s == 1 else A, width=3)
        dot(ax, ay, 6, P)
    elif i == 3:
        xx = 224 - 24 * v
        ang = u * 2 * pi

        def rot(h, j):
            return (xx + (h + 24 * v) * cos(ang) - j * sin(ang), 102 + (h + 24 * v) * sin(ang) + j * cos(ang))
        xx = 224 - 12 * v
        d.polygon([rot(h - 12 * v, j) for h, j in [(-44, -15), (44, -15), (44, 15), (-44, 15)]], V)
        dot(*rot(34 - 12 * v, 0), 6, F)
        dot(xx, 102, 5, P)
    elif i == 4:
        path = lambda q: (44 + 360 * q, 102 - 61 * sin(k * pi * q))
        line([path(j / 200) for j in range(201)], M)
        poly(*path(p), 13, 3, atan2(-61 * k * pi * cos(k * pi * p), 360), A)
    elif i in [5, 6]:
        for j in range(7):
            s = clip((p - j * 0.009 * k) / 0.65)
            z = 68 + 310 * ease(s)
            if i == 5:
                z = 66 + 254 * ease(p / 0.53) + j * (5 + 2 * v) * exp(-6 * max(0, p - 0.53)) * sin(15 * max(0, p - 0.53))
            if j:
                line([last, (z, 36 + 22 * j)], M, 3)
            last = (z, 36 + 22 * j)
            dot(*last, 10 - j * 0.65, A if not j else V)
    elif i == 7:
        line([(54, 170), (394, 170)], M)
        h = 1 - (0.1 + 0.079 * v) * max(0, 1 - abs(t - 0.5) * 12) + k * 0.035 * sin(4 * pi * t) ** 2
        dot(224, 170 - 26 * h - 112 * (1 - (1 - abs(2 * t - 1)) ** 2), 26 / h, A, 26 * h)
    elif i == 8:
        for j in range(5 + k * 3):
            r = clip((p - 0.38) * 2)
            dot(224 + 115 * r * cos(j * 2.4), 102 + 70 * r * sin(j * 2.4), 1 + 4 * sin(pi * r), V)
        poly(x, 102, 28, 6, a, A)

    # Kinetic type
    elif i <= 16:
        word = ['FORM', 'SYNC', 'WAVE', 'GRID', 'TYPE'][v]
        if i == 9:
            mask = Image.new('L', im.size)
            m = ImageDraw.Draw(mask)
            txt(m, 224, 103, word, 85, 255)
            yy, xx = np.indices((H, W))
            q = [xx / W, 1 - xx / W, yy / H, 1 - yy / H, abs(xx - 224) / 224][v]
            im.paste(A, (0, 0, W, H), Image.fromarray(np.where(q < u, np.array(mask), 0).astype('uint8')))
        if i in [10, 11, 12]:
            seq = [list(word), ['MOVE', 'IN', word], ['01   /   MOTION', '02   /   ' + word, '03   /   STUDY']][i - 10]
            for j, w in enumerate(seq):
                z = ease((p - j * (0.09 + v * 0.027)) / 0.4)
                if z > 0:
                    txt(d, [110 + 76 * j, 91 + 133 * j, 224][i - 10], (102 if i != 12 else 50 + j * 51) + 29 * (1 - z), w, int([65, 37, 29][i - 10] * (0.56 + 0.44 * z)), [A, F, V, P][j])
        if i == 13:
            shapes = [[(0, 0), (0, 1), (0.5, 1), (1, 1), (1, 0)], [(0, 1), (0, 0), (0.5, 0.5), (1, 0), (1, 1)], [(0, 0), (0.25, 0.5), (0.5, 1), (0.75, 0.5), (1, 0)], [(0, 0), (0.25, 1), (0.5, 0.5), (0.75, 1), (1, 0)], [(0, 1), (0, 0), (0.5, 0.5), (1, 1), (1, 0)]]
            ps = [(166 + 116 * mix(r, h, u), 43 + 116 * mix(s, j, u)) for (r, s), (h, j) in zip(shapes[v], shapes[k % 5])]
            line(ps, A, 10)
            for pt in ps:
                dot(*pt, 5, P)
        if i == 14:
            for j, ch in enumerate('SPACE'):
                txt(d, 224 + (j - 2) * (39 + u * (6 + 10 * v)), 100, ch, 51, F)
        if i == 15:
            mask = Image.new('L', im.size)
            txt(ImageDraw.Draw(mask), 224, 102, word, 107, 255)
            ink = Image.new('RGB', im.size, V)
            md = ImageDraw.Draw(ink)
            for j in range(-3, 10):
                md.line((j * 77 + t * 77, 0, j * 77 + t * 77 - 100, 204), A, 34)
            im.paste(ink, (0, 0), mask)
        if i == 16:
            for j, ch in enumerate(word):
                z = max(0, 1 - abs(t - (0.12 + j * (0.12 + 0.02 * v))) * 9)
                txt(d, 113 + j * 74, 94, ch, int(56 + 24 * z), A if z > 0.4 else F)
                dot(42 + 364 * (0.12 + j * (0.12 + 0.02 * v)), 169, 5, V)
            line([(42 + 364 * t, 149), (42 + 364 * t, 187)], P)

    # Shapes and paths
    elif i <= 24:
        if i == 17:
            n = v + 3
            ps = []
            for j in range(180):
                h = j * T / 180
                r = 73 * mix(1, cos(pi / n) / cos(h % (T / n) - pi / n), u)
                ps.append((224 + r * cos(h), 102 + r * sin(h)))
            d.polygon(ps, V)
            line(ps + [ps[0]], A, 3)
        if i == 18:
            ps = [(39 + 370 * j / 150, 102 + 61 * mix(sin(pi * j / 150), sin((k + 1) * pi * j / 150), u)) for j in range(151)]
            line(ps, A, 4)
            for pt in ps[::15]:
                dot(*pt, 4, P)
        if i == 19:
            for j in range(0, 360, 36):
                d.arc((149, 27, 299, 177), j + t * 36, j + t * 36 + 24, A, 2 + int((6 + v * 8) * u))
        if i in [20, 23]:
            if i == 20:
                ps = pts(224, 102, 71, 241, -pi / 2) if v == 0 else [(224 + (42 + 29 * cos((v + 1) * T * j / 240)) * cos(T * j / 240), 102 + (42 + 29 * cos((v + 1) * T * j / 240)) * sin(T * j / 240)) for j in range(241)]
            else:
                ps = [(43 + 362 * j / 240 + 14 * sin(T * j * k / 40), 102 - 55 * sin(T * k * j / 240)) for j in range(241)]
            line(ps, G, 3)
            end = int(u * 240)
            line(ps[:end + 1], A, 4)
            dot(*ps[end], 6, P)
        if i == 21:
            ps = [(xx, 102 + 31 * sin(k * T * xx / 344 + a)) for xx in range(52, 397)]
            d.polygon([(x, y - 27) for x, y in ps] + [(x, y + 27) for x, y in ps[::-1]], V)
            line(ps, A, 3)
        if i == 22:
            yy, xx = np.ogrid[:H, :W]
            field = 0
            for j in range(k + 1):
                field += 27 ** 2 / ((xx - 224 - 110 * cos(a) * cos(j * T / (k + 1))) ** 2 + (yy - 102 - 57 * cos(a) * sin(j * T / (k + 1))) ** 2 + 1)
            d.bitmap((0, 0), Image.fromarray((field > 1).astype('uint8') * 255), V)
            d.bitmap((0, 0), Image.fromarray((field > 1.28).astype('uint8') * 255), A)
        if i == 24:
            for j in range(5 + v * 3):
                h = a + j * T / (5 + v * 3)
                line([(224 + 29 * cos(h), 102 + 29 * sin(h)), (224 + 78 * cos(h), 102 + 78 * sin(h))], pal[j % 5], 6)

    # Masks and transitions
    elif i <= 42:

        def plate(b):
            z = Image.new('RGB', im.size, '#312360' if b else '#113651')
            m = ImageDraw.Draw(z)
            for j in range(5):
                cx = 224 + (j - 2) * 83
                cy = 102 + 34 * sin(a + j)
                m.ellipse((cx - 29, cy - 29, cx + 29, cy + 29), V if b else M)
            if b:
                m.polygon(pts(224, 102, 67, 4, pi / 4), P)
            else:
                m.ellipse((170, 48, 278, 156), A)
            txt(m, 224, 102, 'B' if b else 'A', 55, B)
            return z
        old, new = (plate(0), plate(1))
        m = Image.new('L', im.size)
        md = ImageDraw.Draw(m)
        q = ease((t - 0.25) * 2)
        r = sin(pi * q)
        if i in [25, 28, 29]:
            cx = 224 if i == 25 else -90 + 628 * u
            cy = 102
            size = 500 * u if i == 25 else 81
            md.polygon(pts(cx, cy, size, 3 + v, a if i == 28 else 0), 255 if i != 29 else 55 + 50 * v)
            if i == 28:
                old = Image.new('RGB', im.size, D)
            if i == 29:
                old = Image.new('RGB', im.size, B)
        if i == 26:
            md.regular_polygon((224, 102, 93), 3 + v, fill=255)
            old = Image.new('RGB', im.size, B)
            new = ImageChops.offset(new, int(448 * t), 0)
        if i in [27, 30, 32, 40, 42]:
            yy, xx = np.ogrid[:H, :W]
            z = (xx - 224) * cos(v * pi / 5) + (yy - 102) * sin(v * pi / 5)
            if i == 40:
                z = xx + 28 * np.sin(yy * k * T / 204 + a)
            if i == 32:
                z = abs(z)
            if i == 42:
                z = (z - z.min()) % (110 - 12 * v)
            z = (z - z.min()) / np.ptp(z)
            mask = clip(0)
            mask = np.clip(0.5 + (u - z) * (2 + k * 3), 0, 1) if i == 30 else z < (q if i >= 33 else u) + 1e-05
            m = Image.fromarray((255 * mask).astype('uint8'))
        if i == 31:
            xx = [224, 0, 448, 0, 448][v]
            yy = [102, 0, 0, 204, 204][v]
            sz = u * (249 if not v else 495)
            md.ellipse((xx - sz, yy - sz, xx + sz, yy + sz), 255)
        if i == 33:
            im = new if t >= (12 + 4 * v) / 40 else old
            return im
        if i in [34, 41]:
            horizontal = v % 2 == 0
            size = W if horizontal else H
            z = ease((t - 0.5) * [8, 7, 5, 4, 3][v] + 0.5) if i == 34 else ease((t - 0.5) * (1.2 + v * 0.19) + 0.5)

            def off(j):
                return (int(j * size), 0) if horizontal else (0, int(j * size))
            im.paste(old, off(-z))
            im.paste(new, off(1 - z))
            if i == 34 and 0 < z < 1:
                stack = [ImageChops.offset(im, *off(0.009 * j * sin(z * pi))) for j in range(-6, 7)]
                im = Image.fromarray(np.mean(stack, axis=0).astype('uint8'))
            return im
        if i in [35, 36]:
            im = old if t < 0.5 else new
            if i == 36:
                im = im.rotate(q * [90, -90, 180, -180, 360][v] if t < 0.5 else (q - 1) * [90, -90, 180, -180, 360][v], resample=Image.Resampling.BICUBIC, fillcolor=D)
            else:
                s = 1 + r * (0.4 + 0.47 * v)
                im = im.resize((round(W * s), round(H * s)), Image.Resampling.BILINEAR)
                left = (im.width - W) // 2
                top = (im.height - H) // 2
                im = im.crop((left, top, left + W, top + H))
            return im
        if i == 37:
            xx = 108 + 58 * v
            dot(xx, 102, 60, A if t < 0.5 else P)
            ring(xx, 102, 75, V if t < 0.5 else M, 4)
            txt(d, xx, 102, 'A' if t < 0.5 else 'B', 48, B)
            return im
        if i == 38:
            for j in range(3 + v):
                xx, yy = pts(224, 102, 67, 3 + v)[j]
                dot(mix(224, xx, q), mix(102, yy, q), 54 - 35 * q, pal[j % 5])
            return im
        if i == 39:
            im = old if t < 0.5 else new
            for j in range(0, H, 6 + v * 6):
                clipbox = (0, j, W, j + 6 + v * 6)
                im.paste(ImageChops.offset(im.crop(clipbox), int(88 * r * sin(j + 43 * t))), clipbox)
            return im
        im = Image.composite(new, old, m)

    # Camera motion
    elif i <= 51 or i == 61:
        yaw = (u - 0.5) * (0.22 + 0.11 * v) if i == 43 else 0
        pitch = (u - 0.5) * (0.16 + 0.04 * v) if i == 44 else 0
        f = 200 + u * (60 + v * 48) if i == 45 else 250
        dz = u * (0.6 + 0.42 * v) if i == 46 else 0
        orbit = (u - 0.5) * (0.5 + v * 0.5) if i in [48, 61] else 0
        slide = (u - 0.5) * (1 + k * 0.55) if i in [47, 49, 61] else 0
        if i == 51:
            yaw = 0.012 * k * sin(11 * a) * sin(a / 2) ** 2
            pitch = 0.009 * k * cos(7 * a) * sin(a / 2) ** 2
        line([(0, 102 + f * tan(pitch)), (448, 102 + f * tan(pitch))], G)
        for j, z in enumerate([11, 8, 5]):
            layer = Image.new('RGBA', im.size)
            l = ImageDraw.Draw(layer)
            for b in range(-6, 7):
                X = b * 3.5 + (1 - j) * 1.65 - slide
                Y = 1.1 - j * 0.7
                Z = z - dz
                if i == 50:
                    X = b * 6 + (1 - j) * 2.3
                X, Z = (X * cos(orbit) + (z - 8) * sin(orbit), 8 - X * sin(orbit) + (Z - 8) * cos(orbit))
                X, Z = (X * cos(yaw) - Z * sin(yaw), Z * cos(yaw) + X * sin(yaw))
                Y, Z = (Y * cos(pitch) + Z * sin(pitch), Z * cos(pitch) - Y * sin(pitch))
                if Z < 1:
                    continue
                cx = 224 + f * X / Z
                cy = 102 + f * Y / Z
                rad = f * 0.54 / Z
                if i == 47 and b == 0 and (j == 1):
                    cx = 224
                if j == 1 and b == 0:
                    l.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=P)
                else:
                    l.polygon(pts(cx, cy, rad, 3 + j, -pi / 2), fill=[M, V, A][j])
                l.line((cx, cy + rad, cx, cy + rad * 2), fill=L, width=2)
            if i == 50:
                layer = layer.filter(ImageFilter.GaussianBlur(abs(2 * u - j) * (1 + k * 0.84)))
            im = Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')

    # Particles and procedural motion
    elif i <= 59:
        rng = random.Random(802)
        if i == 55:
            line([(24, 182), (424, 182)], L)
        for j in range(52 if i != 55 else 6):
            z = (t + j / 52) % 1
            h = j * 2.4
            rx = rng.random()
            ry = rng.random()
            if i == 52:
                dot(224 + z * 180 * cos(h), 102 + z * 95 * sin(h), 1 + sin(pi * z) * (k + 1), pal[j % 3])
            if i == 53:
                ang = -pi / 2 + (rx - 0.5) * (0.32 + k * 0.39)
                dot(224 + 170 * z * cos(ang), 187 + 170 * z * sin(ang), 3, pal[j % 3])
            if i == 54:
                if j < 3:

                    def follow(s):
                        return (224 + 149 * cos(s + j * 2.09), 102 + 65 * sin(k * s + j * 2.09))
                    for m in range(20):
                        dot(*follow(a - 0.017 * (20 - m)), 1 + m / 5, pal[j])
                    dot(*follow(a), 7, F)
            if i == 55:
                h = 124 - 11 * j
                g = 990.0
                e = 0.35 + 0.11 * v
                sec = t * 2 - 0.065 * j
                dt = sqrt(2 * h / g)
                if sec < dt:
                    y = h - g * max(0, sec) ** 2 / 2
                else:
                    sec -= dt
                    vel = g * dt * e
                    for _ in range(32):
                        if sec <= 2 * vel / g:
                            break
                        sec -= 2 * vel / g
                        vel *= e
                    y = max(0, vel * sec - g * sec ** 2 / 2)
                dot(64 + j * 64, 170 - y, 11, pal[j % 5])
            if i == 56:
                dot(28 + j * 7.6, 102 + 62 * sin(a + j * k * T / 52), 3.5, A)
            if i == 57:
                dot(30 + rx * 388, 174 - ease((p - ry * (0.1 + 0.14 * v)) / 0.32) * 140, 3 + rx * 3, pal[j % 5])
            if i == 58:
                z = sum((sin(a * l + j * 0.07 * l + 2 * cos(l)) * 1 / l for l in range(1, 3 + k)))
                dot(26 + j * 7.7, 102 + 38 * z, 4, V)
            if i == 59:
                x0 = (rx * W + t * W) % W
                yy = 25 + ry * 154
                dot((x0 + 34 * sin(k * yy * pi / H) * sin(a)) % W, yy, 4, A if rx < 0.5 else V)
        if i == 59:
            for j in range(9):
                ps = [((j * 50 + t * W) % W + 34 * sin(k * yy * pi / H) * sin(a), yy) for yy in range(19, 186)]
                line(ps, M, 2)

    # Spatial motion and lighting
    elif i <= 67:
        if i in [60, 62, 67]:
            angle = a if i == 60 else 0.48 if i == 62 else u * pi / 2
            depth = 0.12 + u * (0.3 + k * 0.28) if i == 62 else 1
            pitch = 0.18 + 0.155 * v if i != 62 else 0.36
            vv = []
            for X, Y, Z in [(x, y, z * depth) for z in [-1, 1] for y in [-1, 1] for x in [-1, 1]]:
                X, Z = (X * cos(angle) - Z * sin(angle), X * sin(angle) + Z * cos(angle))
                Y, Z = (Y * cos(pitch) - Z * sin(pitch), Y * sin(pitch) + Z * cos(pitch))
                vv.append((224 + 285 * X / (6 + Z), 102 + 285 * Y / (6 + Z), Z))
            faces = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5], [0, 1, 5, 4], [2, 3, 7, 6]]
            for j in sorted(range(6), key=lambda h: -sum((vv[l][2] for l in faces[h]))):
                ps = [vv[l][:2] for l in faces[j]]
                d.polygon(ps, [V, M, A, P, F, G][j], outline=B, width=2)
                if i == 67 and j in [0, 2]:
                    txt(d, sum((l[0] for l in ps)) / 4, sum((l[1] for l in ps)) / 4, 'A' if j == 0 else 'B', 21, B)
        if i == 63:
            for j in range(28, -1, -1):
                txt(d, 224 + j * cos(a), 102 + j * sin(a), ['CM', '3D', 'FX', 'Aa', '01'][v], 110, V if j else F)
        if i in [64, 65]:
            yy, xx = np.mgrid[-86:86, -86:86] / 84
            z = np.sqrt(np.maximum(0, 1 - xx * xx - yy * yy))
            h = sin(a) * 0.84
            w = -0.45 + 0.21 * v if i == 64 else -0.4
            light = np.array([h, w, 0.76])
            light /= np.linalg.norm(light)
            half = light + [0, 0, 1]
            half /= np.linalg.norm(half)

            def shade(l):
                return np.clip(xx * l[0] + yy * l[1] + z * l[2], 0, 1)
            col = np.clip([24, 19, 53] + shade(light)[:, :, None] * [87, 58, 179] + (shade(half) ** (48 if i == 64 else 6 * 2 ** v))[:, :, None] * [145, 202, 190], 0, 255)
            im.paste(Image.fromarray(col.astype('uint8')), (138, 16), Image.fromarray((z > 0).astype('uint8') * 255))
        if i == 66:
            pt = (113, 128)
            for j in range(3):
                h = -0.18 + 0.3 * sin(a - j * 0.3) + (j - 1) * (0.15 * v)
                nxt = (pt[0] + 75 * cos(h), pt[1] + 75 * sin(h))
                line([pt, nxt], V, 14)
                dot(*pt, 8, F)
                pt = nxt
            dot(*pt, 12, A)

    # Visual effects
    elif i <= 75:
        z = sin(pi * t) ** 2
        if i == 74:
            im.paste('#00cc44' if t < 0.5 else V, (0, 0, W, H))
            if t >= 0.5:
                for j in range(10):
                    line([(0, j * 28), (448, j * 28 - 80)], M, 12)
            poly(224, 102, 71, v + 3, a, P)
            txt(d, 224, 102, 'KEY', 24, B)
        elif i == 75:
            for j, c in enumerate([A, V, P]):
                mm = Image.new('RGB', im.size)
                ImageDraw.Draw(mm).ellipse((124 + j * 43 + 39 * cos(a + j), 46, 236 + j * 43 + 39 * cos(a + j), 158), c)
                im = Image.blend(im, ImageChops.screen(im, mm), 0.18 + 0.16 * v)
        else:
            word = ['WAVE', 'FORM', 'PULSE', 'HALO', 'SYNC'][v]
            mask = Image.new('L', im.size)
            txt(ImageDraw.Draw(mask), 224, 102, word, 95, 255)
            im.paste(F, (0, 0, W, H), mask)
            if i == 68:
                for j in range(0, 204, 7 + v * 3):
                    box = (0, j, W, j + 7 + v * 3)
                    im.paste(ImageChops.offset(im.crop(box), int(32 * z * sin(13 * a + j))), box)
            if i == 69:
                r, g, b = im.split()
                h = int(z * (4 + k * 3))
                im = Image.merge('RGB', (ImageChops.offset(r, h, 0), g, ImageChops.offset(b, -h, 0)))
            if i == 70:
                glow = Image.new('RGB', im.size, B)
                glow.paste(V, (0, 0, W, H), mask.filter(ImageFilter.GaussianBlur(4 + k * 3)).point(lambda x: int(min(255, x * z * 3))))
                im = ImageChops.screen(im, glow)
            if i == 71:
                xx = np.arange(W)
                h = np.exp(-((xx - (t * 760 - 160)) / (24 + v * 21)) ** 2)
                mm = Image.fromarray(np.tile((h * 215).astype('uint8'), (H, 1)))
                l = Image.new('RGB', im.size)
                l.paste(P, (0, 0, W, H), mm)
                im = ImageChops.screen(im, l)
            if i in [72, 73]:
                yy, xx = np.indices((H, W))
                if i == 72:
                    yy = (yy + 16 * np.sin(a + xx * T * k / W)).astype(int)
                else:
                    xx = (xx + 24 * np.cos(yy * k * T / H - a) * np.sin(xx * T / W)).astype(int)
                im = Image.fromarray(np.array(im)[yy % H, xx % W])

    # Data graphics
    elif i <= 83:
        data = [[5, 3, 8, 4, 6], [2, 6, 4, 9, 7], [9, 7, 5, 4, 2], [3, 8, 2, 7, 3], [1, 3, 5, 7, 9]][v]
        if i in [76, 77, 78, 82, 83]:
            for n in range(0, 11, 5):
                line([(57, 168 - 14 * n), (405, 168 - 14 * n)], M if n == 0 else G)
                txt(d, 38, 168 - 14 * n, str(n), 11, L)
            ps = []
            for j, val in enumerate(data):
                xx = 93 + 68 * j
                yy = 168 - val * 14
                txt(d, xx, 185, chr(65 + j), 11, L)
                if i == 78:
                    if u * 4 >= j:
                        ps.append((xx, yy))
                        dot(xx, yy, 5, A)
                        if j < 4 and u * 4 < j + 1:
                            ps.append((xx + 68 * (u * 4 - j), mix(yy, 168 - data[j + 1] * 14, u * 4 - j)))
                    continue
                if i == 82:
                    txt(d, xx, 14, str(val), 12, P)
                    q = ease((p - j * 0.12) / 0.5)
                elif i == 83:
                    q = 1
                elif i == 76:
                    q = ease((p - 0.21 - j * 0.11) / 0.34)
                else:
                    q = u
                hi = i == 83 and min(4, int(t * 5)) == j
                d.rectangle((xx - 19, 168 - q * 14 * val, xx + 19, 168), P if hi else A if i != 83 else M)
                if hi:
                    txt(d, xx, yy - 12, str(val), 14, F)
            if ps:
                line(ps, A, 3)
        if i == 79:
            start = -90
            for j, val in enumerate(data):
                end = start + u * 360 * val / sum(data)
                if end > start:
                    d.pieslice((142, 20, 306, 184), start, end, pal[j])
                start = end
                dot(355, 42 + j * 29, 4, pal[j])
                txt(d, 379, 42 + j * 29, str(val), 13)
            dot(224, 102, 24 + 8 * v, D)
            txt(d, 224, 102, str(sum(data)), 21)
        if i == 80:
            n = round(u * [36, 85, 125, 460, 1200][v])
            txt(d, 224, 91, f'{n:,}', 81, F)
            line([(61, 157), (387, 157)], G, 6)
            line([(61, 157), (61 + 326 * u, 157)], A, 6)
        if i == 81:
            ps = [(58 + 332 * j / (k + 1), 102 + 27 * cos(j * pi)) for j in range(k + 2)]
            line(ps, M, 2)
            for j, pt in enumerate(ps):
                q = ease((p - j * 0.78 / (k + 1)) / 0.21)
                dot(*pt, 18, A if q > 0.6 else G)
                txt(d, *pt, str(j + 1), 14, B if q > 0.6 else F)

    # Looping
    elif i == 84:
        for j in range(k + 1):
            h = a + j * T / (k + 1)
            dot(224 + 141 * cos(h), 102 + 56 * sin(h), 14 + 6 * sin(h), pal[j % 5])
    elif i == 85:
        line([(61, 102), (387, 102)], M)
        dot(224 - 163 * cos(k * a), 102, 17, A)
    elif i == 86:
        poly(224, 102, 75, 3 + v, a, V)
        dot(224 + 60 * cos(a), 102 + 60 * sin(a), 10, P)
    elif i == 87:
        for j in range(4 + k):
            h = j * T / (4 + k)
            dot(224 + 71 * cos(h), 102 + 71 * sin(h), 8 + 7 * cos(h - a), A)
    elif i == 88:
        step = [48, 62, 74, 90, 120][v]
        for j in range(4):
            for l in range(-2, 13):
                poly((l + t + 0.5 * (j % 2)) * step, 26 + 50 * j, 17, 4, 0, [A, V][j % 2])
    elif i == 89:
        for j, h in enumerate((1, k + 1, k + 2)):
            ring(97 + j * 127, 102, 48, M)
            dot(97 + j * 127 + 48 * sin(h * a), 102 - 48 * cos(h * a), 9, pal[j])
            txt(d, 97 + j * 127, 102, str(h) + 'x', 17)
    return im


def render(task):
    number, output = task
    j = number - 1
    topic, v = divmod(j, 5)
    key = topic - 10
    title, name, label, tip = entries[number]
    base = str(output / name)
    if key <= -4:
        label = ['Travel', 'Spin', 'Scale', 'Stagger', 'Arc'][v] + '  /  ' + str(curves[topic]['control_points'])
    if topic < 7:
        num = '3.1'
    elif topic < 11:
        num = f'3.{topic - 4}'
    else:
        start = 1
        for family, count in enumerate((8, 8, 8, 8, 10, 9, 8, 8, 8, 8, 6), 1):
            if key < start + count:
                num = f'4.{family}.{key - start + 1}'
                break
            start += count
    frames = []
    steps = [3, 14, 22, 34] if key < 84 else [0, 9, 19, 30]
    if key == 33:
        steps = [6 + v, 11 + 4 * v, 12 + 4 * v, 31 + v]
    if key == -3:
        steps = [2, 11, 21, 34]
    if key == -1:
        steps = [0, 10, 20, 30]
    if key == 5:
        steps = [8, 20, 25, 32]
    if key == 16:
        steps = [round(40 * (0.12 + j * (0.12 + 0.02 * v))) for j in range(4)]
    if key == 7:
        steps = [0, 15, 20, 25]
    if key in [34, 35, 36, 37, 38, 39, 40, 41, 42]:
        steps = [8, 17, 20, 28]
    board = Image.new('RGB', (1280, 366), B)
    b = ImageDraw.Draw(board)
    txt(b, 32, 36, 'CM   /   ' + num + '    +    ' + str(j + 1).zfill(3), 17, A, 'lm', True)
    txt(b, 32, 83, title, 36, F, 'lm', mx=710)
    txt(b, 1245, 80, label, 22, P, 'rm', True, 490)
    for n in range(40):
        s = scene(key, v, n / 40)
        if n in steps:
            xx = 32 + 308 * steps.index(n)
            board.paste(s.resize((292, 133), Image.Resampling.LANCZOS), (xx, 123))
            txt(b, xx, 277, 'F%02d    %04d ms' % (n, n * 50), 16, L, 'lm', True)
            b.rectangle((xx, 257, xx + 292 * (n + 1) / 40, 260), V)
        fr = Image.new('RGB', (448, 264), B)
        fr.paste(s, (0, 30))
        d = ImageDraw.Draw(fr)
        txt(d, 12, 15, title, 14, F, 'lm', mx=314)
        txt(d, 435, 15, 'CM  /  %03d' % (j + 1), 11, A, 'rm', True)
        txt(d, 12, 249, label, 11, L, 'lm', True, 349)
        txt(d, 435, 249, 'F%02d' % n, 11, P, 'rm', True)
        d.line((0, 262, (n + 1) * 11.2, 262), V, 3)
        frames.append(fr.quantize(96, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE))
    txt(b, 32, 327, tip, 22, F, 'lm', mx=1210)
    board.save(base + '.png')
    frames[0].save(base + '.gif', save_all=True, append_images=frames[1:], duration=50, loop=0, optimize=True, disposal=1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    select = parser.add_mutually_exclusive_group(required=True)
    select.add_argument('--ids', type=int, nargs='+', metavar='ID')
    select.add_argument('--all', action='store_true', help='Render all 500 studies')
    parser.add_argument('--output', type=Path, default=Path('build/studies'))
    parser.add_argument('--jobs', type=int, default=1)
    args = parser.parse_args()
    ids = range(1, 501) if args.all else sorted(set(args.ids))
    if args.jobs < 1 or any(number not in entries for number in ids):
        parser.error('Use positive worker counts and IDs between 1 and 500')
    args.output.mkdir(parents=True, exist_ok=True)
    tasks = [(number, args.output) for number in ids]
    if args.jobs == 1:
        for task in tasks:
            render(task)
    else:
        with multiprocessing.Pool(min(args.jobs, len(tasks))) as pool:
            pool.map(render, tasks)
    print(f'Wrote {len(tasks)} GIF/PNG pairs to {args.output}')


if __name__ == '__main__':
    main()
