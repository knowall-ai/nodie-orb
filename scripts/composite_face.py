#!/usr/bin/env python3
# Composite Nodie's real avatar onto the round screen of the product render.
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

BASE="/home/benw/nodie-orb/render_nodie-2.png"
FACE="/home/benw/GitHub/nodie/.claude/worktrees/agent-a4c7105f10276f78c/assets/avatars/nodie-default.png"
OUT ="/home/benw/nodie-orb/render_nodie_face.png"

base=Image.open(BASE).convert("RGB"); W,Hh=base.size
arr=np.asarray(base).astype(np.int16); V=arr.max(axis=2)

# --- locate the round screen: the near-black disc, excluding feet / Pi / border ---
dark=V<28
ys,xs=np.where(dark)
keep=(ys<Hh*0.80)&(ys>Hh*0.02)&(xs>W*0.12)&(xs<W*0.78)
xs,ys=xs[keep],ys[keep]
x0,x1=np.percentile(xs,1),np.percentile(xs,99)
y0,y1=np.percentile(ys,1),np.percentile(ys,99)
cx,cy=(x0+x1)/2,(y0+y1)/2; rx=(x1-x0)/2; ry=(y1-y0)/2
print("screen ellipse c=(%.0f,%.0f) r=(%.0f,%.0f)"%(cx,cy,rx,ry))

# --- place her head+shoulders in the circle ---
face=Image.open(FACE).convert("RGB"); fw,fh=face.size
scale=(2*rx*1.18)/fw
face=face.resize((int(fw*scale),int(fh*scale)),Image.LANCZOS)
fcx=0.50*face.width; fcy=0.36*face.height            # her face centre in the portrait
px=int(cx-fcx); py=int(cy-0.08*ry-fcy)
layer=Image.new("RGB",(W,Hh),(0,0,0)); layer.paste(face,(px,py))

# --- radial glow/vignette so it reads as an emissive display ---
yy,xx=np.mgrid[0:Hh,0:W]
rr=np.sqrt(((xx-cx)/rx)**2+((yy-cy)/ry)**2)
glow=np.clip(1.18-0.92*rr,0,1)**1.15
larr=np.asarray(layer).astype(np.float32)*glow[...,None]
# slight warm screen lift + black floor
larr=larr*0.96+8
screen=Image.fromarray(np.clip(larr,0,255).astype("uint8"))

# --- feathered elliptical mask, composite onto base ---
mask=Image.new("L",(W,Hh),0)
ImageDraw.Draw(mask).ellipse([cx-rx*0.985,cy-ry*0.985,cx+rx*0.985,cy+ry*0.985],fill=255)
mask=mask.filter(ImageFilter.GaussianBlur(3))
out=Image.composite(screen,base,mask)

# --- glossy top reflection + tiny wordmark ---
gloss=Image.new("L",(W,Hh),0)
ImageDraw.Draw(gloss).ellipse([cx-rx*0.8,cy-ry*1.05,cx+rx*0.8,cy-ry*0.2],fill=40)
gloss=gloss.filter(ImageFilter.GaussianBlur(40))
out=Image.composite(Image.new("RGB",(W,Hh),(255,255,255)),out,gloss)
d=ImageDraw.Draw(out)
d.text((cx,cy+ry*0.72),"Nodie",anchor="mt",fill=(150,150,155))

out.save(OUT); print("wrote",OUT,out.size)
