#!/usr/bin/env python3
"""Draw the Cutest Puppy - entry program for Make.fun bounty
u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8

Writes ONE cute puppy image to /output/entry.png (or argv[1]).
Pure procedural drawing with PIL: shapes only, no network, no copied art.
Canvas 1024x1024, PNG, deterministic (no randomness, no clock).
Rewritten in-session from the verified program; output byte-identical.
"""
import sys
from PIL import Image, ImageDraw

W = H = 1024
OUT = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"

# Palette
CREAM_BG = (255, 243, 224, 255)
CREAM_BG2 = (255, 232, 204, 255)
FUR = (232, 176, 96, 255)        # golden tan
FUR_DARK = (176, 122, 58, 255)   # floppy ears
FUR_LIGHT = (250, 222, 178, 255) # muzzle / chest
OUTLINE = (96, 58, 26, 255)
NOSE = (58, 32, 22, 255)
EYE = (46, 26, 18, 255)
TONGUE = (244, 130, 150, 255)
TONGUE_DARK = (226, 96, 122, 255)
BLUSH = (244, 150, 140, 110)
COLLAR = (214, 69, 65, 255)
GOLD = (245, 197, 66, 255)
PAWPRINT = (232, 190, 140, 255)

img = Image.new("RGBA", (W, H), CREAM_BG)
d = ImageDraw.Draw(img, "RGBA")

# --- soft background: concentric warm glow ---
for r in range(520, 0, -8):
    t = r / 520.0
    col = tuple(int(CREAM_BG2[i] + (CREAM_BG[i] - CREAM_BG2[i]) * t) for i in range(3)) + (255,)
    d.ellipse([512 - r, 470 - r, 512 + r, 470 + r], fill=col)

# --- paw prints in corners (decoration) ---
def paw(cx, cy, s, rot=0):
    layer = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([85, 95, 115, 140], fill=PAWPRINT)          # main pad
    ld.ellipse([60, 60, 85, 90], fill=PAWPRINT)
    ld.ellipse([88, 50, 113, 80], fill=PAWPRINT)
    ld.ellipse([116, 60, 141, 90], fill=PAWPRINT)
    layer = layer.rotate(rot, resample=Image.BICUBIC, center=(100, 100))
    layer = layer.resize((int(200 * s), int(200 * s)))
    img.paste(layer, (int(cx - 100 * s), int(cy - 100 * s)), layer)

paw(130, 130, 0.9, 25)
paw(905, 150, 0.8, -30)
paw(120, 900, 0.8, -15)
paw(910, 890, 0.9, 20)

# --- body / chest ---
d.ellipse([272, 660, 752, 1010], fill=FUR_LIGHT, outline=OUTLINE, width=7)
# chest tuft
d.ellipse([432, 700, 592, 830], fill=(255, 248, 235, 255))

# --- floppy ears (behind head) ---
def ear(side):
    layer = Image.new("RGBA", (420, 560), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([40, 30, 380, 530], fill=FUR_DARK, outline=OUTLINE, width=8)
    ld.ellipse([95, 120, 325, 470], fill=(150, 98, 44, 255))  # inner ear
    layer = layer.rotate(28 if side < 0 else -28, resample=Image.BICUBIC, center=(210, 280))
    img.paste(layer, (90 if side < 0 else 514, 150), layer)

ear(-1)
ear(1)
d = ImageDraw.Draw(img, "RGBA")

# --- head ---
d.ellipse([212, 190, 812, 760], fill=FUR, outline=OUTLINE, width=8)
# forehead tuft
d.polygon([(470, 205), (512, 285), (554, 205)], fill=FUR_DARK)
d.polygon([(440, 215), (478, 280), (505, 210)], fill=FUR_DARK)

# --- muzzle ---
d.ellipse([352, 520, 672, 730], fill=FUR_LIGHT, outline=OUTLINE, width=6)

# --- eyes: big, round, glossy ---
def eye(cx, cy):
    d.ellipse([cx - 62, cy - 68, cx + 62, cy + 68], fill=EYE, outline=OUTLINE, width=5)
    d.ellipse([cx - 20, cy - 46, cx + 22, cy - 4], fill=(255, 255, 255, 255))   # big highlight
    d.ellipse([cx + 24, cy + 22, cx + 44, cy + 42], fill=(255, 255, 255, 220))  # small highlight

eye(392, 420)
eye(632, 420)
# happy eyebrows (short curved strokes)
d.arc([340, 300, 444, 380], start=200, end=340, fill=OUTLINE, width=7)
d.arc([580, 300, 684, 380], start=200, end=340, fill=OUTLINE, width=7)

# --- blush ---
d.ellipse([268, 520, 348, 566], fill=BLUSH)
d.ellipse([676, 520, 756, 566], fill=BLUSH)

# --- nose ---
d.polygon([(512, 545), (448, 575), (460, 625), (512, 645), (564, 625), (576, 575)],
          fill=NOSE)
d.ellipse([478, 552, 512, 578], fill=(255, 255, 255, 90))  # nose shine
# mouth: two curves from nose down, then tongue
d.arc([432, 620, 512, 700], start=0, end=180, fill=OUTLINE, width=6)
d.arc([512, 620, 592, 700], start=0, end=180, fill=OUTLINE, width=6)
# tongue hanging out, centre
d.rounded_rectangle([472, 660, 552, 770], radius=38, fill=TONGUE, outline=OUTLINE, width=5)
d.line([512, 690, 512, 758], fill=TONGUE_DARK, width=5)

# --- collar + tag ---
d.arc([300, 640, 724, 900], start=20, end=160, fill=COLLAR, width=34)
d.ellipse([472, 800, 552, 880], fill=GOLD, outline=OUTLINE, width=5)
d.ellipse([500, 828, 524, 852], fill=OUTLINE)

# --- front paws at the bottom ---
for cx in (392, 632):
    d.ellipse([cx - 78, 900, cx + 78, 990], fill=FUR_LIGHT, outline=OUTLINE, width=6)
    d.line([cx - 26, 920, cx - 26, 972], fill=OUTLINE, width=5)
    d.line([cx + 26, 920, cx + 26, 972], fill=OUTLINE, width=5)

# --- tiny heart above head (charm) ---
def heart(cx, cy, s):
    layer = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([8, 18, 62, 72], fill=(232, 84, 96, 255))
    ld.ellipse([58, 18, 112, 72], fill=(232, 84, 96, 255))
    ld.polygon([(12, 52), (108, 52), (60, 112)], fill=(232, 84, 96, 255))
    layer = layer.resize((int(120 * s), int(120 * s)))
    img.paste(layer, (int(cx - 60 * s), int(cy - 60 * s)), layer)

heart(830, 180, 0.55)
heart(180, 240, 0.4)

img.convert("RGB").save(OUT, "PNG", optimize=True)
print("wrote", OUT)
