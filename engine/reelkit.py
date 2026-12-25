"""reelkit: motion-graphics helpers for 1080x1920 Reels (cairocffi -> ffmpeg).
Episodes import everything with `from reelkit import *` and define D, SC, DARKS.
The palette is switched per scene by frame(), and pushed into the episode module too."""
import cairocffi as C, math, sys, os, subprocess
W,H=1080,1920
BG=(0.969,0.957,0.925);INK=(0.078,0.157,0.294);BLUE=(0.122,0.306,0.612);RED=(0.702,0.212,0.176)
SOFT=(0.290,0.337,0.439);MUTED=(0.541,0.576,0.651);CARD=(1,1,1);BORDER=(0.886,0.867,0.808);TINT=(0.902,0.906,0.918);WHITE=(1,1,1);BG2=BG;PANEL=INK;GL=0.55;ONACC=WHITE;GOLD=(0.80,0.60,0.18);DARK=False
D=[]; SC=[]; DARKS=set(); NS=0; EP=None
def clamp(x,a=0,b=1): return max(a,min(b,x))
def eo(x): x=clamp(x); return 1-(1-x)**3
def eb(x):
    x=clamp(x); c1=1.70158; c3=c1+1
    return 1+c3*(x-1)**3+c1*(x-1)**2
def seg(t,a,d): return clamp((t-a)/d)
def font(c,size,bold=True):
    c.select_font_face("Poppins",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL); c.set_font_size(size)
def txt(c,x,y,s,size,col=None,bold=True,al=1,align="l"):
    col=col or INK
    font(c,size,bold); e=c.text_extents(s); w=e[4]
    if align=="c": x-=w/2
    elif align=="r": x-=w
    c.set_source_rgba(*col,al); c.move_to(x,y); c.show_text(s); return w
def rr(c,x,y,w,h,r,fill=None,stroke=None,al=1,lw=2,path_only=False):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
    if path_only: return
    if fill is not None and tuple(fill)==tuple(CARD) and stroke is not None:
        c.new_path()
        for k,(dy,aa) in enumerate([(14,0.05),(8,0.06),(3,0.07)]):
            rr(c,x,y+dy,w,h,r,(0,0,0),None,al*aa)
        c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
    if fill: c.set_source_rgba(*fill,al); c.fill_preserve() if stroke else c.fill()
    if stroke: c.set_source_rgba(*stroke,al); c.set_line_width(lw); c.stroke()
    c.new_path()
def words(c,lines,x,y,size,t,start,stag=0.22,col=None,lh=1.14):
    col=col or INK
    k=0
    for li,line in enumerate(lines):
        cx=x
        for wd in line.split(" "):
            p=eb(seg(t,start+k*stag,0.45)); a=clamp(p*1.4)
            font(c,size); w=c.text_extents(wd+" ")[4]
            txt(c,cx,y+li*size*lh+(1-p)*40,wd,size,col,True,a); cx+=w; k+=1
def bg(c,T):
    g=C.LinearGradient(0,0,W*0.4,H); g.add_color_stop_rgb(0,*BG); g.add_color_stop_rgb(1,*BG2); c.set_source(g); c.paint()
    c.set_source_rgba(*(GOLD if DARK else BLUE),0.07)
    for gx in range(1,12):
        for gy in range(1,20): c.arc(gx*100,gy*100,2.6,0,2*math.pi); c.fill()
    c.set_source_rgba(*TINT,GL); c.arc(980+30*math.sin(T*0.5),700+20*math.cos(T*0.4),380,0,2*math.pi); c.fill()
    c.set_source_rgba(*TINT,0.35*GL/0.55); c.arc(60-20*math.sin(T*0.3),1500,300,0,2*math.pi); c.fill()
def header(c,si,t,d):
    gap=10; w=(W-180-gap*(NS-1))/NS
    for j in range(NS):
        x=90+j*(w+gap); rr(c,x,215,w,8,4,BORDER)
        f=1 if j<si else (t/d if j==si else 0)
        if f>0: rr(c,x,215,w*f,8,4,BLUE)
    c.set_source_rgb(*INK); c.set_line_width(4); c.arc(130,290,34,0,2*math.pi); c.stroke()
    txt(c,130,301,"CJ",26,INK,True,1,"c"); txt(c,186,290,"CA JAIDEEP",26); txt(c,186,324,"@jaideep.ca",22,MUTED,False)
def kicker(c,s,t,col=None):
    col=col or BLUE; txt(c,90,520,s,32,col,True,eo(seg(t,0,0.4)))
    rr(c,90,544,90*eo(seg(t,0.1,0.5)),6,3,GOLD)
def foot(c,s,t,at=1.0): txt(c,90,1590,s,26,MUTED,False,eo(seg(t,at,0.5)))
def tag(c,x,y,label,col,t,a0):
    p=eb(seg(t,a0,0.4)); w=len(label)*21+56
    rr(c,x,y,w,64,32,col,None,clamp(p*1.5)); txt(c,x+w/2,y+43,label,26,ONACC,True,clamp(p*1.5),"c")
def row(c,y,h,t,a0,tg,tcol,title,sub,subs=None):
    p=eo(seg(t,a0,0.5)); x=90-(1-p)*500
    rr(c,x,y,840,h,22,CARD,BORDER,clamp(p*2))
    rr(c,x+24,y+h/2-26,170,52,12,tcol,None,clamp(p*2)); txt(c,x+109,y+h/2+9,tg,19,ONACC,True,clamp(p*2),"c")
    txt(c,x+220,y+h/2-4,title,36,INK,True,clamp(p*2))
    for i,s in enumerate(sub): txt(c,x+220,y+h/2+36+i*32,s,26,SOFT,False,clamp(p*2))
def check(c,x,y,p,col):
    c.set_source_rgba(*col,1); c.set_line_width(7); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    pts=[(x-14,y+2),(x-4,y+13),(x+16,y-12)]
    L1=math.dist(pts[0],pts[1]);L2=math.dist(pts[1],pts[2]);tot=L1+L2;d=p*tot
    c.move_to(*pts[0])
    if d<=L1:
        f=d/L1; c.line_to(pts[0][0]+(pts[1][0]-pts[0][0])*f,pts[0][1]+(pts[1][1]-pts[0][1])*f)
    else:
        c.line_to(*pts[1]); f=(d-L1)/L2; c.line_to(pts[1][0]+(pts[2][0]-pts[1][0])*f,pts[1][1]+(pts[2][1]-pts[1][1])*f)
    c.stroke()
LIGHT=dict(BG=(0.985,0.975,0.950),BG2=(0.93,0.95,0.92),INK=(0.03,0.17,0.14),BLUE=(0.05,0.38,0.31),RED=(0.72,0.27,0.17),SOFT=(0.27,0.38,0.35),MUTED=(0.45,0.56,0.52),CARD=(1,1,1),BORDER=(0.84,0.88,0.84),TINT=(0.80,0.90,0.84),GL=0.5,PANEL=(0.03,0.17,0.14),ONACC=(1,1,1),DARK=False)
DARKP=dict(BG=(0.03,0.17,0.14),BG2=(0.05,0.27,0.22),INK=(0.97,0.95,0.90),BLUE=(0.86,0.67,0.27),RED=(0.95,0.58,0.45),SOFT=(0.78,0.85,0.81),MUTED=(0.56,0.68,0.63),CARD=(0.07,0.27,0.22),BORDER=(0.14,0.38,0.31),TINT=(0.86,0.67,0.27),GL=0.07,PANEL=(0.08,0.38,0.31),ONACC=(0.03,0.17,0.14),DARK=True)

def configure(ep):
    """ep: episode module with D (seconds per scene), SC (scene functions), DARKS (set of dark scene indexes)."""
    global D,SC,DARKS,NS,EP
    D,SC,DARKS,EP=ep.D,ep.SC,getattr(ep,"DARKS",set()),ep; NS=len(D)
def frame(c,i,t):
    P=DARKP if i in DARKS else LIGHT
    globals().update(P)
    if EP is not None: vars(EP).update(P)
    d=D[i]; T=sum(D[:i])+t
    bg(c,T); header(c,i,t,d); SC[i](c,t,d)
    f=max(1-t/0.3,0,(t-(d-0.25))/0.25)
    if f>0: c.set_source_rgba(*BG,clamp(f)); c.paint()
def surf(): 
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H); return s,C.Context(s)
