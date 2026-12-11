#!/usr/bin/env python3
"""Composite Nodie's avatar onto the glossy screen of the CAD render."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

HERO = sys.argv[1] if len(sys.argv) > 1 else "hero.png"
AV = sys.argv[2] if len(sys.argv) > 2 else \
    "/home/benw/GitHub/nodie/.claude/worktrees/agent-a4c7105f10276f78c/assets/avatars/nodie-default.png"
OUT = sys.argv[3] if len(sys.argv) > 3 else "hero_nodie.png"

hero = Image.open(HERO).convert("RGB")
W, H = hero.size
arr = np.asarray(hero).astype(int)
bright = arr.sum(2)

# the screen is the near-black glossy disc: darkest region, central
mask = bright < 50
yy, xx = np.mgrid[0:H, 0:W]
central = (xx > W*0.18) & (xx < W*0.82) & (yy > H*0.18) & (yy < H*0.72)
sm = mask & central
ys, xs = np.where(sm)
x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
bw, bh = x1 - x0, y1 - y0

av = Image.open(AV).convert("RGB")
aw, ah = av.size
scale = max(bw/aw, bh/ah)
av2 = av.resize((int(aw*scale), int(ah*scale)), Image.LANCZOS)
# crop, biased upward so her face sits in the upper-middle of the screen
left = av2.size[0]//2 - bw//2
top = int(av2.size[1]*0.28) - bh//2
left = max(0, min(av2.size[0]-bw, left))
top = max(0, min(av2.size[1]-bh, top))
face = av2.crop((left, top, left+bw, top+bh))

# soft elliptical mask to the screen shape
m = Image.new("L", (bw, bh), 0)
ImageDraw.Draw(m).ellipse((2, 2, bw-3, bh-3), fill=255)
m = m.filter(ImageFilter.GaussianBlur(4))

# under-glass: slightly dim + a touch more contrast
face = ImageEnhance.Brightness(face).enhance(0.9)
face = ImageEnhance.Contrast(face).enhance(1.05)

hero.paste(face, (x0, y0), m)

# faint glass vignette at the screen edge for depth
vig = Image.new("L", (bw, bh), 0)
ImageDraw.Draw(vig).ellipse((2, 2, bw-3, bh-3), fill=255)
inner = vig.filter(ImageFilter.GaussianBlur(10))
shade = Image.new("RGB", (bw, bh), (0, 0, 0))
edge = Image.composite(Image.new("L", (bw, bh), 90),
                       Image.new("L", (bw, bh), 0),
                       Image.eval(inner, lambda p: 255-p))
hero.paste(shade, (x0, y0), Image.composite(edge, Image.new("L", (bw, bh), 0), m))

hero.save(OUT)
print(f"screen bbox=({x0},{y0})-({x1},{y1}) size={bw}x{bh} -> {OUT}")
