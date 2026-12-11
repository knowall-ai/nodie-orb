#!/usr/bin/env python3
# Software renderer for the Nodie Clock-Orb concept -> PNG. numpy + Pillow only.
import numpy as np, math, datetime
from PIL import Image, ImageDraw, ImageFilter

W, H = 1600, 1280
tris = []            # (p0,p1,p2, rgb)
def quad(a,b,c,d,col): tris.append((a,b,c,col)); tris.append((a,c,d,col))

# ---- palette ----
BODY=(66,73,82); DARK=(17,19,24); CAP=(40,46,52); FOOT=(80,90,101); SCREEN=(9,10,13)

# ---- orb geometry (local: +z = screen faces viewer) ----
R=58.5; Rg=51.5; D=41.0; n=84; zs=-1.8
orb=[]
def oquad(a,b,c,d,col): orb.append((a,b,c,col)); orb.append((a,c,d,col))
def v(x,y,z): return np.array([x,y,z],float)
# barrel
for i in range(n):
    a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n
    oquad(v(R*math.cos(a0),R*math.sin(a0),0), v(R*math.cos(a1),R*math.sin(a1),0),
          v(R*math.cos(a1),R*math.sin(a1),-D), v(R*math.cos(a0),R*math.sin(a0),-D), BODY)
# front bezel annulus (Rg..R) at z=0
for i in range(n):
    a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n
    oquad(v(Rg*math.cos(a0),Rg*math.sin(a0),0), v(Rg*math.cos(a1),Rg*math.sin(a1),0),
          v(R*math.cos(a1),R*math.sin(a1),0),  v(R*math.cos(a0),R*math.sin(a0),0), DARK)
# recessed screen disc (fan) at zs
for i in range(n):
    a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n
    orb.append((v(0,0,zs), v(Rg*math.cos(a0),Rg*math.sin(a0),zs), v(Rg*math.cos(a1),Rg*math.sin(a1),zs), SCREEN))
# inner wall between bezel and screen (short ring)
for i in range(n):
    a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n
    oquad(v(Rg*math.cos(a0),Rg*math.sin(a0),0), v(Rg*math.cos(a1),Rg*math.sin(a1),0),
          v(Rg*math.cos(a1),Rg*math.sin(a1),zs), v(Rg*math.cos(a0),Rg*math.sin(a0),zs), (11,12,15))
# back cap
for i in range(n):
    a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n
    orb.append((v(0,0,-D), v(Rg*math.cos(a1),Rg*math.sin(a1),-D), v(Rg*math.cos(a0),Rg*math.sin(a0),-D), CAP))

# ---- tilt the orb back 13 deg about X, lift, push into scene ----
t=math.radians(13)
Rx=np.array([[1,0,0],[0,math.cos(-t),-math.sin(-t)],[0,math.sin(-t),math.cos(-t)]])
OFF=v(0,6,-20)
def xf(p): return Rx@p + OFF
orb=[(xf(a),xf(b),xf(c),col) for (a,b,c,col) in orb]
tris += orb

# ground level from lowest orb vertex
miny=min(min(a[1],b[1],c[1]) for a,b,c,_ in orb)
gy=miny-1.0

# ---- cradle foot (not tilted) ----
def box(cx,cz,sx,sy,sz,col):
    x0,x1=cx-sx/2,cx+sx/2; y0,y1=gy-sy,gy; z0,z1=cz-sz/2,cz+sz/2
    P=[v(x0,y0,z0),v(x1,y0,z0),v(x1,y1,z0),v(x0,y1,z0),
       v(x0,y0,z1),v(x1,y0,z1),v(x1,y1,z1),v(x0,y1,z1)]
    for a,b,c,d in [(0,1,2,3),(5,4,7,6),(4,0,3,7),(1,5,6,2),(3,2,6,7),(4,5,1,0)]:
        quad(P[a],P[b],P[c],P[d],col)
box(0,-14, 128,12,54, FOOT)                 # base slab
for sx in (-1,1):                            # two cradle arms
    box(sx*50,-18, 8,46,26, (70,79,89))

# ---- camera ----
center=v(0,2,-20); az=0.62; el=0.22; dist=355; fov=32
eye=center+dist*v(math.cos(el)*math.sin(az),math.sin(el),math.cos(el)*math.cos(az))
fwd=center-eye; fwd/=np.linalg.norm(fwd)
right=np.cross(fwd,v(0,1,0)); right/=np.linalg.norm(right)
up=np.cross(right,fwd)
fpix=(W/2)/math.tan(math.radians(fov)/2)
cx,cy=W/2,H/2
def cam(p):
    d=p-eye; return np.array([d@right, d@up, d@fwd])
def proj(p):
    c=cam(p); z=c[2]
    if z<=1: return None
    return (cx+fpix*c[0]/z, cy-fpix*c[1]/z, z)

light=v(-0.45,0.78,0.55); light/=np.linalg.norm(light)

# ---- shade + painter sort ----
draw_list=[]
for a,b,c,col in tris:
    pa,pb,pc=proj(a),proj(b),proj(c)
    if not(pa and pb and pc): continue
    nrm=np.cross(b-a,c-a); L=np.linalg.norm(nrm)
    if L<1e-6: continue
    nrm/=L
    cen=(a+b+c)/3
    if nrm@(eye-cen)<0: nrm=-nrm             # face the camera
    inten=0.34+0.72*max(0,nrm@light)
    inten+=0.10*max(0,nrm@v(0.6,0.2,-0.7))   # cool fill
    rgb=tuple(int(max(0,min(255,ch*inten))) for ch in col)
    zc=cam(cen)[2]
    draw_list.append((zc,[(pa[0],pa[1]),(pb[0],pb[1]),(pc[0],pc[1])],rgb))
draw_list.sort(key=lambda t:-t[0])

# ---- compose ----
img=Image.new("RGB",(W,H),(14,17,22))
# background gradient
bg=Image.new("RGB",(1,H))
for y in range(H):
    f=y/H; r=int(16+10*f); g=int(19+12*f); b=int(26+16*f); bg.putpixel((0,y),(r,g,b))
img=bg.resize((W,H))
dr=ImageDraw.Draw(img)
# contact shadow
sh=Image.new("L",(W,H),0); ds=ImageDraw.Draw(sh)
pc=proj(v(0,gy+1,-16))
if pc: ds.ellipse([pc[0]-230,pc[1]-46,pc[0]+230,pc[1]+46],fill=120)
sh=sh.filter(ImageFilter.GaussianBlur(34))
img=Image.composite(Image.new("RGB",(W,H),(0,0,0)),img,sh)
dr=ImageDraw.Draw(img)
# triangles
for _,poly,rgb in draw_list:
    dr.polygon(poly,fill=rgb)

# ---- clock face drawn on the screen plane (local -> world -> pixel) ----
def plane(u,wv):                              # local (u,v) on screen plane at z=zs
    return xf(v(u,wv,zs+0.05))
def pp(u,wv):
    q=proj(plane(u,wv)); return (q[0],q[1]) if q else None
now=datetime.datetime.now()
# ticks
for i in range(60):
    ang=i/60*2*math.pi; big=(i%5==0)
    r1=40 if big else 42.5; r2=45.5
    a=pp(math.sin(ang)*r1, math.cos(ang)*r1); b=pp(math.sin(ang)*r2, math.cos(ang)*r2)
    if a and b: dr.line([a,b], fill=(205,214,223) if big else (74,84,94), width=5 if big else 2)
def hand(frac,length,width,col):
    ang=frac*2*math.pi
    a=pp(0,0); b=pp(math.sin(ang)*length, math.cos(ang)*length)
    if a and b: dr.line([a,b],fill=col,width=width)
s=now.second+now.microsecond/1e6; m=now.minute+s/60; h=(now.hour%12)+m/60
hand(h/12,24,10,(230,237,243)); hand(m/60,36,6,(230,237,243)); hand(s/60,40,3,(247,147,26))
cdot=pp(0,0)
if cdot: dr.ellipse([cdot[0]-6,cdot[1]-6,cdot[0]+6,cdot[1]+6],fill=(247,147,26))
# faint orange rim hint (Nodie)
for i in range(120):
    a0=i/120*2*math.pi; a1=(i+1)/120*2*math.pi
    p0=pp(math.sin(a0)*47.5,math.cos(a0)*47.5); p1=pp(math.sin(a1)*47.5,math.cos(a1)*47.5)
    if p0 and p1: dr.line([p0,p1],fill=(247,147,26),width=2)

# ---- downsample for AA, label, save ----
out=img.resize((1000,800),Image.LANCZOS)
d2=ImageDraw.Draw(out)
d2.text((18,770),"Nodie Clock-Orb  -  Pi 4 + Waveshare 4\" DSI Round (concept v1)",fill=(120,130,140))
out.save("/home/benw/nodie-orb/render.png")
print("wrote /home/benw/nodie-orb/render.png", out.size)
