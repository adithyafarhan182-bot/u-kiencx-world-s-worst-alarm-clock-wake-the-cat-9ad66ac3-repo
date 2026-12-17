"""World's worst alarm clock vs. an impossibly sleepy orange cat.

One caption-free cartoon, drawn entirely in code with PIL at 4x and
downsampled, written to /output/entry.png (1024x1024, no text anywhere).
"""
import math
import os

from PIL import Image, ImageDraw

SS = 4                      # supersampling factor
W = 1024
INK = (20, 33, 61)          # deep navy outline
CREAM = (255, 243, 214)
ORANGE = (245, 158, 66)
ORANGE_D = (217, 119, 6)
PINK = (255, 170, 165)
RED = (230, 57, 70)
GOLD = (255, 209, 102)
TEAL = (42, 157, 143)

img = Image.new("RGB", (W * SS, W * SS), (23, 63, 95))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * SS


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(cx, cy, rx, ry, fill, outline=INK, width=7):
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry),
              fill=fill, outline=outline, width=sc(width) if outline else 1)


def circ(cx, cy, r, fill, outline=INK, width=7):
    ell(cx, cy, r, r, fill, outline, width)


def blob(cx, cy, rx, ry, rot_deg, fill, outline=INK, width=7):
    rot = math.radians(rot_deg)
    pts = []
    for i in range(72):
        t = 2 * math.pi * i / 72
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((sc(cx + x * math.cos(rot) - y * math.sin(rot)),
                    sc(cy + x * math.sin(rot) + y * math.cos(rot))))
    d.polygon(pts, fill=fill)
    if outline:
        d.line(pts + [pts[0]], fill=outline, width=sc(width), joint="curve")


def line(pts, fill=INK, width=7):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill,
           width=sc(width), joint="curve")
    for x, y in (pts[0], pts[-1]):          # round caps
        r = width / 2
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=fill)


def poly(pts, fill, outline=INK, width=7):
    p = [(sc(x), sc(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=sc(width), joint="curve")


def arc(cx, cy, rx, ry, a0, a1, fill=INK, width=7):
    d.arc(box(cx - rx, cy - ry, cx + rx, cy + ry), a0, a1,
          fill=fill, width=sc(width))


def rrect(x0, y0, x1, y1, r, fill, outline=INK, width=7):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                        outline=outline, width=sc(width) if outline else 1)


def star(cx, cy, r, fill=GOLD, rot=-90):
    pts = []
    for i in range(10):
        rad = r if i % 2 == 0 else r * 0.45
        a = math.radians(rot + i * 36)
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    poly(pts, fill, INK, 4)


def drop(cx, cy, s, fill=(140, 220, 255)):
    poly([(cx, cy - s), (cx + s * 0.55, cy + s * 0.25),
          (cx - s * 0.55, cy + s * 0.25)], fill, INK, 4)
    circ(cx, cy + s * 0.3, s * 0.58, fill, INK, 4)
    circ(cx - s * 0.2, cy + s * 0.2, s * 0.16, (255, 255, 255), None)


# ---------------------------------------------------------------- backdrop
for y in range(W):                          # vertical night-to-dawn gradient
    t = y / W
    col = (int(18 + 34 * t), int(52 + 55 * t), int(92 + 58 * t))
    d.line([(0, sc(y)), (sc(W), sc(y))], fill=col, width=sc(1))

# round sunrise window, upper left: it is definitely morning
circ(215, 205, 150, (255, 214, 165), INK, 10)
d.pieslice(box(65, 55, 365, 355), 180, 360, fill=(255, 170, 120))
circ(215, 235, 62, (255, 190, 80), INK, 6)          # sun, already up
for a in range(0, 360, 45):                          # sun rays
    r0, r1 = 78, 102
    line([(215 + r0 * math.cos(math.radians(a)), 235 + r0 * math.sin(math.radians(a))),
          (215 + r1 * math.cos(math.radians(a)), 235 + r1 * math.sin(math.radians(a)))],
         (255, 160, 70), 9)
line([(215, 55), (215, 355)], INK, 8)                # window cross
line([(65, 205), (365, 205)], INK, 8)
arc(215, 205, 150, 150, 0, 360, INK, 10)
for sx, sy, sr in ((470, 110, 16), (560, 70, 12), (90, 430, 13), (960, 120, 15)):
    star(sx, sy, sr, (255, 240, 190))

# ---------------------------------------------------------------- the bed
rrect(-30, 760, 1054, 1060, 40, (255, 238, 205), INK, 8)     # mattress
blob(150, 735, 235, 92, -4, (255, 205, 220))                  # big pillow
blob(150, 735, 235, 92, -4, None, INK, 7)
arc(60, 720, 60, 34, 20, 160, (240, 160, 190), 6)
arc(250, 760, 70, 36, 20, 160, (240, 160, 190), 6)
# blanket the cat has kicked into a heap, lower left
blob(310, 950, 380, 115, -3, TEAL)
for bx, by in ((120, 930), (260, 975), (430, 925), (540, 970), (180, 1000)):
    circ(bx, by, 16, (255, 255, 255, 90), None)
arc(310, 950, 380, 115, 0, 180, INK, 7)

# ---------------------------------------------------------------- the cat
# tail curling up behind the body, tip twitching in its sleep
line([(560, 760), (660, 720), (685, 620), (640, 545)], ORANGE, 52)
line([(560, 760), (660, 720), (685, 620), (640, 545)], ORANGE, 40)
for tx, ty in ((668, 668), (678, 605)):
    line([(tx - 22, ty + 12), (tx + 20, ty - 14)], ORANGE_D, 13)
circ(640, 540, 30, CREAM)

blob(400, 705, 320, 175, -6, ORANGE)                # sprawling body
blob(430, 745, 205, 112, -6, CREAM, None)           # cream belly
for i, sx in enumerate((250, 330, 415, 500)):       # back stripes
    arc(sx, 640 - (i % 2) * 14, 34, 58, 200, 335, ORANGE_D, 15)
# hind paw kicked out, toe beans up
blob(640, 815, 88, 52, 18, ORANGE)
for tx, ty in ((672, 788), (702, 805), (712, 838)):
    circ(tx, ty, 13, PINK, INK, 4)
blob(665, 838, 30, 21, 18, PINK, INK, 4)

# head, sunk into the pillow
poly([(205, 470), (225, 330), (330, 420)], ORANGE)           # left ear
poly([(235, 445), (245, 375), (300, 425)], PINK, None)
poly([(430, 405), (520, 320), (535, 465)], ORANGE)           # right ear (flopped target)
poly([(465, 410), (505, 360), (512, 440)], PINK, None)
circ(365, 545, 185, ORANGE)
for sx in (300, 365, 430):                                   # forehead stripes
    line([(sx, 378), (sx + (sx - 365) // 6, 432)], ORANGE_D, 16)
blob(365, 625, 118, 82, 0, CREAM, None)                      # muzzle patch
arc(255, 545, 52, 40, 15, 165, INK, 11)                      # closed happy eyes
arc(475, 545, 52, 40, 15, 165, INK, 11)
poly([(340, 600), (392, 600), (366, 632)], (244, 114, 140))  # nose
arc(318, 618, 48, 38, 10, 150, INK, 8)                       # blissful smile
arc(412, 618, 48, 38, 30, 170, INK, 8)
circ(232, 615, 34, (255, 150, 150, 150), None)               # cheeks
circ(500, 615, 34, (255, 150, 150, 150), None)
for wy in (585, 612, 639):                                   # whiskers
    line([(255, wy), (150, wy - 14)], INK, 5)
    line([(478, wy), (585, wy - 14)], INK, 5)
# one paw clamped firmly over its left ear: not hearing a thing
blob(205, 500, 62, 88, 24, ORANGE)
for i in range(3):
    line([(178 + i * 26, 438), (186 + i * 26, 478)], ORANGE_D, 8)
# the other paw hugging a little fish plush
blob(520, 700, 95, 55, -18, ORANGE)
blob(565, 742, 72, 40, -12, (120, 200, 235))
poly([(628, 718), (678, 688), (672, 762)], (90, 170, 220))
circ(528, 730, 8, INK, None)
arc(505, 752, 26, 18, 300, 80, INK, 5)
# dream bubbles drifting up, bigger and bigger: deep, deep sleep
for bx, by, br in ((435, 305, 18), (505, 232, 27), (590, 148, 40)):
    circ(bx, by, br, (220, 240, 255, 200), INK, 5)
star(590, 148, 20, GOLD)
circ(366, 655, 15, (200, 235, 255, 190), INK, 4)             # sleep bubble on nose

# ---------------------------------------------------------------- the clock
# A small red alarm clock on the bed, throwing absolutely everything at
# the problem at once: trumpet, hammer, cymbal and a tickling feather.
CX, CY, CR = 795, 585, 138

# noodle arms first (behind the body), each ending in a tool
line([(700, 520), (620, 440), (600, 400)], RED, 26)          # trumpet arm
line([(865, 470), (920, 385), (905, 320)], RED, 26)          # hammer arm
line([(915, 620), (975, 660), (955, 735)], RED, 26)          # cymbal arm
line([(705, 660), (610, 700), (520, 672)], RED, 24)          # feather arm
# slipping feet
line([(740, 705), (700, 775), (655, 790)], INK, 20)
line([(855, 705), (905, 770), (955, 760)], INK, 20)
blob(660, 796, 34, 17, 0, INK, None)
blob(962, 758, 36, 18, 0, INK, None)
for mx, my in ((640, 815), (700, 828), (930, 800)):          # skid marks
    arc(mx, my, 42, 14, 15, 165, (190, 170, 150), 6)

# bells, hammering themselves silly
blob(712, 420, 72, 52, -32, GOLD)
blob(878, 420, 72, 52, 32, GOLD)
arc(700, 408, 44, 30, 180, 300, (255, 240, 190), 9)          # bell shine
arc(866, 408, 44, 30, 240, 360, (255, 240, 190), 9)
line([(795, 452), (795, 392)], INK, 14)
circ(795, 382, 24, RED)
for r in (92, 122):                                          # bell vibration
    arc(712, 420, r, r * 0.8, 150, 285, GOLD, 8)
    arc(878, 420, r, r * 0.8, 255, 30, GOLD, 8)
star(795, 340, 26, (255, 240, 170))                          # clang burst

# body and face (no numerals: dots only, so no text-like marks)
circ(CX, CY, CR, RED, INK, 9)
circ(CX, CY, CR - 26, CREAM, INK, 6)
for i in range(12):
    a = math.radians(i * 30)
    circ(CX + 92 * math.sin(a), CY - 92 * math.cos(a),
         9 if i % 3 == 0 else 5, INK, None)
line([(CX, CY), (CX + 44, CY - 40)], INK, 12)                # hands: morning!
line([(CX, CY), (CX - 8, CY - 62)], INK, 9)
circ(CX, CY, 13, RED)
# cracks of pure exhaustion on the rim
line([(700, 500), (722, 528), (706, 552)], INK, 5)
line([(895, 655), (868, 668), (884, 692)], INK, 5)
# bulging eyes, both locked on the cat; screaming mouth
for ex in (CX - 48, CX + 48):
    circ(ex, CY - 38, 34, (255, 255, 255), INK, 6)
    circ(ex - 13, CY - 34, 13, INK, None)
    circ(ex - 17, CY - 40, 4, (255, 255, 255), None)
arc(CX - 48, CY - 82, 38, 24, 195, 330, INK, 9)              # strained brows
arc(CX + 48, CY - 82, 38, 24, 210, 345, INK, 9)
blob(CX, CY + 58, 40, 50, 0, (120, 30, 45))                  # wide-open scream
blob(CX, CY + 82, 26, 22, 0, (244, 114, 140), None)         # tongue
for sx, sy, ss in ((668, 452, 20), (928, 470, 24), (950, 560, 17), (655, 600, 15)):
    drop(sx, sy, ss)                                         # flying sweat

# trumpet, blasting straight into the cat's unprotected ear
line([(600, 400), (545, 428)], GOLD, 20)
poly([(545, 428), (470, 378), (462, 478)], GOLD)             # bell cone
ell(466, 428, 16, 52, (255, 225, 150))
for r, wdt in ((58, 10), (92, 9), (126, 8)):                 # sound waves
    arc(466, 428, r, r * 0.92, 118, 242, (255, 190, 80), wdt)
circ(600, 400, 20, CREAM)                                    # gripping hand
# hammer whacking its own bell
line([(905, 320), (878, 372)], (160, 105, 60), 18)
poly([(838, 330), (922, 306), (938, 356), (854, 382)], (120, 130, 150))
circ(892, 348, 19, CREAM)
star(862, 392, 28, (255, 240, 170))
# cymbal, crashed against the bedpost side
blob(955, 752, 78, 30, -14, GOLD)
circ(955, 738, 18, (230, 170, 60))
circ(955, 735, 19, CREAM)
for r in (95, 128):
    arc(955, 752, r, r * 0.62, 300, 80, GOLD, 7)
# feather tickling the cat's nose: the cat just smiles wider
line([(520, 672), (482, 652)], (255, 255, 255), 7)
blob(438, 632, 50, 17, -24, (255, 250, 240))
blob(432, 626, 38, 11, -24, (255, 205, 220), None)
line([(392, 650), (482, 612)], (230, 160, 180), 5)
circ(520, 672, 18, CREAM)
for sx, sy in ((415, 575), (478, 585)):                      # tickle sparkles
    star(sx, sy, 12, (255, 240, 190))

# props of earlier failed attempts, tipped over on the bed
poly([(868, 872), (940, 872), (928, 942), (880, 942)], (90, 170, 220))   # bucket
arc(904, 872, 36, 14, 0, 360, INK, 6)
for dx, dy in ((845, 905), (820, 940), (955, 925)):          # spilled drops
    drop(dx, dy, 13)
blob(745, 962, 58, 14, 0, (150, 95, 55), None)               # spilled coffee
rrect(668, 895, 738, 958, 12, (255, 255, 255))               # empty coffee mug
ell(703, 898, 35, 11, (150, 95, 55))
arc(742, 926, 24, 22, 290, 110, INK, 8)
circ(703, 930, 13, RED, None)

# ---------------------------------------------------------------- finish
out = img.resize((W, W), Image.LANCZOS)
try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.png"
except OSError:
    os.makedirs("output", exist_ok=True)
    path = os.path.join("output", "entry.png")
out.save(path, optimize=True)
print("wrote", path, out.size, os.path.getsize(path), "bytes")
