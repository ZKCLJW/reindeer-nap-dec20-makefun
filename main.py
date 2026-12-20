#!/usr/bin/env python3
"""Draw a wordless Christmas Eve gag: a reindeer fast asleep in the snow,
harness half buckled, while the loaded sleigh waits behind it.

Pure Python standard library. Writes a 1024x1024 PNG to /output/entry.png
(or $MAKEFUN_OUTPUT_DIR/entry.png when that variable is set).
"""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def span(y, x0, x1, rgb):
    if y < 0 or y >= H:
        return
    x0 = max(0, int(x0))
    x1 = min(W - 1, int(x1))
    if x1 < x0:
        return
    row = bytes(rgb) * (x1 - x0 + 1)
    i = (y * W + x0) * 3
    px[i:i + len(row)] = row


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        span(y, cx - dx, cx + dx, rgb)


def ring(cx, cy, rx, ry, thick, rgb):
    ellipse(cx, cy, rx, ry, rgb)


def poly(points, rgb):
    ys = [p[1] for p in points]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        nodes = []
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            span(y, nodes[i], nodes[i + 1], rgb)


def thick_line(x1, y1, x2, y2, width, rgb):
    steps = max(2, int(math.hypot(x2 - x1, y2 - y1)))
    r = width / 2
    for s in range(steps + 1):
        t = s / steps
        ellipse(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, r, r, rgb)


def curve(points, width, rgb):
    for a, b in zip(points, points[1:]):
        thick_line(a[0], a[1], b[0], b[1], width, rgb)


def bez(p0, p1, p2, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        out.append((x, y))
    return out


# ---------- palette ----------
SKY_TOP = (16, 32, 78)
SKY_BOT = (74, 116, 176)
SNOW = (238, 245, 252)
SNOW_SH = (196, 216, 238)
PINE = (24, 84, 66)
PINE_D = (16, 62, 50)
TRUNK = (92, 58, 36)
BROWN = (166, 106, 62)
BROWN_D = (128, 78, 42)
CREAM = (243, 222, 190)
MUZZLE = (224, 178, 138)
ANTLER = (120, 84, 52)
RED = (196, 38, 44)
RED_D = (150, 26, 34)
GOLD = (244, 190, 64)
GREEN = (42, 140, 84)
WHITE = (255, 255, 255)
INK = (38, 30, 34)
MOON = (250, 240, 198)

# ---------- sky ----------
for y in range(H):
    t = y / H
    c = tuple(int(SKY_TOP[i] + (SKY_BOT[i] - SKY_TOP[i]) * t) for i in range(3))
    span(y, 0, W - 1, c)

# stars (fixed pseudo-random scatter)
seed = 20261220
for _ in range(170):
    seed = (seed * 1103515245 + 12345) % (2 ** 31)
    x = seed % W
    seed = (seed * 1103515245 + 12345) % (2 ** 31)
    y = seed % 560
    r = 2 if seed % 5 else 3
    ellipse(x, y, r, r, (255, 252, 230))

# moon with a sleepy crescent shadow
ellipse(856, 148, 74, 74, MOON)
ellipse(832, 130, 13, 13, (238, 224, 176))
ellipse(876, 172, 10, 10, (238, 224, 176))
ellipse(862, 112, 8, 8, (238, 224, 176))

# distant hills and snowfield
ellipse(150, 760, 560, 190, (206, 226, 246))
ellipse(920, 740, 520, 210, (216, 233, 250))
for y in range(700, H):
    t = (y - 700) / (H - 700)
    c = tuple(int(SNOW[i] + (SNOW_SH[i] - SNOW[i]) * t * 0.55) for i in range(3))
    span(y, 0, W - 1, c)
ellipse(512, 1010, 700, 190, SNOW)


def pine(x, base, h, rgb):
    poly([(x, base - h), (x - h * 0.30, base - h * 0.34), (x + h * 0.30, base - h * 0.34)], rgb)
    poly([(x, base - h * 0.82), (x - h * 0.38, base - h * 0.10), (x + h * 0.38, base - h * 0.10)], rgb)


pine(88, 742, 330, PINE_D)
pine(196, 756, 250, PINE)
pine(946, 748, 310, PINE_D)
pine(852, 760, 210, PINE)

# falling snow dots
seed = 777
for _ in range(90):
    seed = (seed * 1103515245 + 12345) % (2 ** 31)
    x = seed % W
    seed = (seed * 1103515245 + 12345) % (2 ** 31)
    y = seed % 860
    ellipse(x, y, 4, 4, WHITE)

# ---------- the waiting sleigh (right, behind the reindeer) ----------
# runners
curve(bez((598, 856), (760, 892), (946, 852)), 13, GOLD)
curve(bez((946, 852), (984, 838), (978, 792)), 13, GOLD)
thick_line(660, 826, 648, 862, 12, GOLD)
thick_line(884, 822, 900, 856, 12, GOLD)
# body
poly([(620, 700), (950, 700), (918, 824), (668, 824)], RED)
poly([(620, 700), (950, 700), (936, 748), (636, 748)], RED_D)
ellipse(786, 706, 168, 34, RED)
ellipse(786, 700, 150, 26, (222, 70, 66))
# curled front of the sleigh
curve(bez((936, 724), (1002, 700), (996, 622)), 30, RED)
ellipse(990, 614, 34, 34, RED)
ellipse(990, 614, 17, 17, GOLD)
# gift sack and boxes piled in the sleigh
ellipse(742, 640, 104, 92, GREEN)
ellipse(742, 574, 52, 34, (34, 118, 70))
thick_line(700, 592, 784, 592, 14, GOLD)
for (gx, gy, gs, gc) in [(842, 622, 86, (70, 110, 200)), (884, 552, 68, (240, 170, 60)),
                         (790, 548, 58, (210, 80, 140))]:
    poly([(gx - gs // 2, gy - gs // 2), (gx + gs // 2, gy - gs // 2),
          (gx + gs // 2, gy + gs // 2), (gx - gs // 2, gy + gs // 2)], gc)
    thick_line(gx, gy - gs // 2, gx, gy + gs // 2, 10, WHITE)
    thick_line(gx - gs // 2, gy, gx + gs // 2, gy, 10, WHITE)
# a string of lights along the sleigh rim
for i, lx in enumerate(range(646, 940, 42)):
    ly = 716 + int(10 * math.sin(i * 1.4))
    ellipse(lx, ly, 10, 12, [GOLD, (90, 200, 240), (240, 110, 160), (120, 230, 140)][i % 4])

# ---------- slack reins from sleigh to the half-on harness ----------
curve(bez((640, 736), (520, 852), (452, 800)), 9, (96, 58, 34))
curve(bez((640, 766), (540, 900), (470, 838)), 9, (96, 58, 34))

# ---------- the reindeer, curled up asleep in a snow nest ----------
ellipse(372, 872, 300, 66, SNOW_SH)          # nest shadow
ellipse(372, 852, 292, 62, WHITE)            # nest rim
# tucked legs poking out, hooves up
thick_line(240, 846, 150, 884, 44, BROWN)
thick_line(300, 866, 224, 916, 42, BROWN_D)
ellipse(142, 888, 30, 20, INK)
ellipse(216, 920, 30, 20, INK)
# round body
ellipse(396, 752, 212, 138, BROWN)
ellipse(430, 788, 168, 100, (182, 122, 74))
ellipse(520, 716, 96, 92, BROWN)             # shoulder hump
# cream belly patch
ellipse(360, 818, 104, 48, CREAM)
# tail
ellipse(202, 706, 30, 40, CREAM)
# neck drooping down to a pillow of snow
curve(bez((500, 700), (520, 752), (516, 806)), 92, BROWN)
ellipse(548, 856, 118, 40, WHITE)            # snow pillow
ellipse(548, 846, 104, 34, (246, 250, 255))

# head resting sideways on the pillow, eyes shut
ellipse(556, 788, 104, 84, BROWN)
ellipse(624, 822, 62, 46, MUZZLE)            # muzzle
ellipse(670, 812, 24, 20, RED)               # shiny red nose
ellipse(662, 804, 8, 6, (255, 170, 160))
# closed eye: a happy downward arc, plus lashes
curve(bez((526, 776), (556, 796), (586, 776)), 9, INK)
thick_line(534, 786, 522, 798, 6, INK)
thick_line(556, 792, 556, 806, 6, INK)
# rosy cheek and a small contented mouth
ellipse(572, 822, 26, 16, (240, 150, 140))
curve(bez((608, 850), (634, 862), (656, 848)), 7, INK)
# floppy ear
ellipse(482, 724, 52, 26, BROWN_D)
ellipse(482, 724, 34, 15, (232, 180, 150))
# antlers, one flopped against the snow
curve(bez((520, 716), (494, 624), (448, 560)), 17, ANTLER)
thick_line(482, 640, 420, 612, 13, ANTLER)
thick_line(464, 596, 420, 540, 12, ANTLER)
thick_line(496, 668, 436, 668, 12, ANTLER)
curve(bez((576, 712), (608, 622), (670, 566)), 17, ANTLER)
thick_line(614, 636, 680, 612, 13, ANTLER)
thick_line(640, 598, 690, 542, 12, ANTLER)
thick_line(596, 666, 658, 672, 12, ANTLER)
# a bauble dangling from one antler tine
thick_line(690, 542, 690, 578, 4, GOLD)
ellipse(690, 596, 19, 19, (70, 150, 230))
ellipse(683, 589, 6, 6, WHITE)
# Santa hat slipped down over one eye
poly([(484, 742), (548, 640), (650, 700), (576, 756)], RED)
curve(bez((548, 640), (632, 612), (670, 672)), 34, RED)
ellipse(674, 684, 27, 27, WHITE)
thick_line(492, 742, 572, 752, 30, WHITE)

# ---------- the half-on harness ----------
# one strap buckled snugly round the chest...
curve(bez((486, 640), (560, 740), (500, 864)), 30, RED_D)
for t in range(9):  # gold bells along the buckled strap
    a = -0.9 + t * 0.24
    bx = 522 + 58 * math.sin(a)
    by = 752 + 104 * math.sin(a * 1.15)
    ellipse(bx, by, 13, 13, GOLD)
    ellipse(bx - 4, by - 4, 4, 4, WHITE)
# ...the other strap never made it: it trails loose in the snow,
# buckle open, bells scattered where the reindeer gave up
curve(bez((452, 856), (360, 932), (238, 918)), 26, RED_D)
curve(bez((238, 918), (168, 910), (150, 858)), 26, RED_D)
# open buckle: a gold frame lying in the snow
for (x1, y1, x2, y2) in [(128, 830, 186, 830), (186, 830, 186, 878),
                         (186, 878, 128, 878), (128, 878, 128, 830)]:
    thick_line(x1, y1, x2, y2, 11, GOLD)
thick_line(186, 854, 226, 838, 8, GOLD)      # the loose buckle pin
for (bx, by) in [(330, 928), (268, 906), (402, 904), (196, 928)]:
    ellipse(bx, by, 14, 14, GOLD)
    ellipse(bx - 4, by - 4, 4, 4, WHITE)

# snore puffs drifting up from the nose (no words, just breath)
for (cx, cy, r) in [(700, 742, 13), (724, 676, 18), (756, 596, 25)]:
    ellipse(cx, cy, r, int(r * 0.78), (226, 238, 252))
    ellipse(cx - r // 3, cy - r // 4, r // 2, r // 3, WHITE)

# footprints that wander in and stop at the nest
for (fx, fy) in [(84, 952), (140, 972), (198, 952), (104, 902), (168, 916)]:
    ellipse(fx, fy, 17, 9, SNOW_SH)

# ---------- write the PNG ----------
raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))


def chunk(tag, data):
    c = struct.pack(">I", len(data)) + tag + data
    return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)


png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9))
       + chunk(b"IEND", b""))
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.png"), "wb") as f:
    f.write(png)
print(f"wrote {out_dir}/entry.png ({len(png)} bytes)")
