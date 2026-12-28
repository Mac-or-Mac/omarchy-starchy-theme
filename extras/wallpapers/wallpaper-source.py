"""Starfield wallpapers.  still NAME out.png | intro NAME out.mp4  (stripes, switchback, loop, starbound, starmap, armillary, ascent, crossing,
slingshot, cascade, orbitals, gravitywell, signal, beacon, helix, infinity, meteors, ridgeline)"""
import cairo, math, sys, subprocess
import numpy as np
from multiprocessing import Pool
W,H=1560,1040; FPS=60; TAU=2*math.pi
hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(1,3,5))
BG,LINE=hx('#030304'),hx('#3a3a40')
BLUE,SKY,GOLD,ORANGE,RED,WHITE=map(hx,('#304c7a','#6a92cf','#d7a64b','#e06236','#c82337','#f4f5f7'))
STR=[BLUE,SKY,GOLD,ORANGE,RED]
mix=lambda a,b,t:tuple(x+(y-x)*t for x,y in zip(a,b))

def contours(sw,sh,seed):
    """Faint survey-map contour lines, as an ARGB surface."""
    r=np.random.default_rng(seed); s=sw/W
    y,x=np.mgrid[0:sh,0:sw].astype(np.float32)/s; f=np.zeros_like(x)
    for _ in range(9):
        a=r.uniform(0,TAU); k=TAU/r.uniform(420,1100)
        f+=np.sin(k*(x*math.cos(a)+y*math.sin(a))+r.uniform(0,TAU))
    f*=1.15; gy,gx=np.gradient(f); g=np.hypot(gx,gy)+1e-4
    d=np.abs(f-np.round(f))/g
    al=np.clip(1.1*s-d+.5,0,1)*.30*np.clip(g*s*260,0,1)
    out=np.zeros((sh,sw,4),np.uint8)
    for i,c in enumerate((LINE[2],LINE[1],LINE[0])): out[...,i]=(c*al*255*1.3).clip(0,al*255)
    out[...,3]=al*255
    return out

def star4(c,x,y,r):
    c.move_to(x,y-r)
    for i in range(1,8):
        a=-math.pi/2+i*TAU/8; q=r if i%2==0 else r*.22
        c.line_to(x+q*math.cos(a),y+q*math.sin(a))
    c.close_path(); c.fill()
def disc(c,x,y,r,col,a=1): c.set_source_rgba(*col,a); c.arc(x,y,r,0,TAU); c.fill()
def ring(c,x,y,r,col,w,a=1): c.set_source_rgba(*col,a); c.set_line_width(w); c.arc(x,y,r,0,TAU); c.stroke()

def emblem(c,x,y,r):
    """Constellation patch, drawn on a 60-unit radius."""
    c.save(); c.translate(x,y); c.scale(r/60,r/60)
    disc(c,0,0,64,BG); c.save(); c.arc(0,0,60,0,TAU); c.clip()
    c.set_source_rgb(*hx('#4a6796')); c.paint()
    for d in(-1,1): disc(c,d*68,-26,46,BLUE); disc(c,d*76,-24,42,hx('#1f3358'))
    disc(c,0,82,58,GOLD); disc(c,5,86,57,ORANGE); disc(c,-9,90,55,RED); c.restore()
    c.set_source_rgb(*WHITE)
    for a,b,q in((0,-32,9.5),(0,-3,7.5),(-32.5,13,5.5),(32.5,13,5.5),(-18.5,-11,4),(18.5,-11,4),(-12,13,4),(12,13,4)): star4(c,a,b,q)
    ring(c,0,0,60,WHITE,1.8); c.restore()


SEEDS={'stripes':(4,5,(1330,215,82)),'switchback':(11,6,(1330,790,82)),'loop':(23,7,(940,530,92)),
       'starbound':(31,12,(1330,800,82)),'starmap':(42,13,(1340,850,82)),'armillary':(57,14,(1390,870,70)),'ascent':(68,15,(780,800,92)),
       'crossing':(71,21,(1230,520,92)),'slingshot':(72,22,(560,520,92)),'cascade':(73,23,(1330,210,82)),'orbitals':(74,24,(1390,870,70)),
       'gravitywell':(75,25,(860,500,50)),'signal':(76,26,(1340,190,82)),'beacon':(77,27,(170,170,82)),'helix':(78,28,(1340,880,82)),
       'infinity':(79,29,(380,520,80)),'meteors':(80,30,(1340,860,82)),'ridgeline':(81,31,(780,215,95))}
SPARK={'stripes':((168,640,9),(392,120,7),(1130,250,8),(1420,620,10),(1010,90,5),(480,470,5)),
       'switchback':((210,190,10),(420,430,6),(150,560,5),(820,90,6),(1190,560,8),(960,930,7),(1450,470,5)),
       'loop':((170,170,9),(380,480,7),(90,520,5),(1440,330,10),(1300,120,6),(1420,590,5),(560,960,6)),
       'starbound':((180,200,9),(420,380,6),(760,150,7),(1450,470,6),(980,880,5)),'starmap':((180,170,8),(330,860,7),(1450,180,9),(980,560,5),(700,960,5)),
       'armillary':((190,190,9),(300,820,6),(1370,200,10),(1290,560,5),(110,560,5)),'ascent':((210,240,9),(420,110,6),(1330,200,8),(1450,560,6),(120,600,5))}
_SP=((190,230,9),(430,120,6),(1010,150,7),(1450,420,8),(1120,900,6),(300,900,7))
def space(name,sw,sh):
    cs,ss,em=SEEDS[name]; s=cairo.ImageSurface(cairo.FORMAT_RGB24,sw,sh); c=cairo.Context(s); c.scale(sw/W,sh/H)
    c.set_source_rgb(*BG); c.paint()
    a=contours(sw,sh,cs); m=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,sw,sh)
    c.save(); c.identity_matrix(); c.set_source_surface(m,0,0); c.paint(); c.restore()
    r=np.random.default_rng(ss)
    for _ in range(420):
        x,y,q=r.uniform(0,W),r.uniform(0,H),r.random(); rad=.6 if q<.7 else 1 if q<.94 else 1.6
        disc(c,x,y,rad,mix(WHITE,GOLD if r.random()<.12 else SKY,r.uniform(0,.5)),r.uniform(.3,.95))
    c.set_source_rgb(*WHITE)
    for x,y,q in SPARK.get(name,_SP): star4(c,x,y,q)
    emblem(c,*em); return s
smooth=lambda x:(lambda v:v*v*v*(v*(v*6-15)+10))(min(1,max(0,x)))

# ---- stripes: rise from below with glowing tips, base whips open, settle ----
XC=780
_q=np.linspace(0,1,400); _y=np.array([570,570+484*.594,570+484*.837,1054]); _m=np.array([1,1,1.8,5])
_B=np.stack([(1-_q)**3,3*(1-_q)**2*_q,3*(1-_q)*_q**2,_q**3]); BY,BM=_y@_B,_m@_B
def stripes(c,t):
    w,g=52,13; y=np.arange(-6,H+15,4.0); spread=np.interp(y,BY,BM)-1
    tau=np.clip(t-1.55-.30*(y-570)/470,0,None); op=1-np.exp(-5.2*tau)*np.cos(6.5*tau); op*=1-np.exp(-(tau*7)**2)
    if t>=4.2: op=np.ones_like(y)
    m=1+spread*op; fade=1-smooth((t-1.0)/1.1)
    for i,col in enumerate(STR):
        mid=-156+i*(w+g)+w/2; e=max(0,t-.12-.09*abs(i-2))/1.35; tip=H+20-(H+240)*e**1.8
        k=np.sin(np.pi/2*np.clip((y-tip)/170,0,1))**.75; ok=y>=tip-4
        if not ok.any(): continue
        X=XC+mid*m+8*fade*np.sin(y/88+t*8+i*.7); hw=w/2*m*k
        strip(c,np.stack([X-hw,y],1)[ok],np.stack([X+hw,y],1)[ok],col)
        if -40<tip<H+20:
            x=XC+mid+8*fade*math.sin(tip/88+t*8+i*.7); g2=cairo.RadialGradient(x,tip+6,0,x,tip+6,34)
            g2.add_color_stop_rgba(0,*mix(col,WHITE,.5),.75); g2.add_color_stop_rgba(1,*col,0)
            c.set_source(g2); c.arc(x,tip+6,34,0,TAU); c.fill(); disc(c,x,tip+6,4.5,mix(col,WHITE,.85))
def strip(c,L,R,col):
    c.set_source_rgb(*col); c.new_path()
    for q in np.concatenate([L,R[::-1]]): c.line_to(*q)
    c.close_path(); c.fill()

# ---- ribbons that follow a path of straights and arcs ----
def path(x,y,a,segs,step=3.0):
    """segs: ('l',length) or ('a',radius,angle), angle>0 turns clockwise on screen."""
    P=[]
    for s in segs:
        n=max(2,int((s[1] if s[0]=='l' else abs(s[1]*s[2]))/step)); L=s[1] if s[0]=='l' else abs(s[1]*s[2])
        for j in range(n):
            u=j/n
            if s[0]=='l': P.append((x+s[1]*u*math.cos(a),y+s[1]*u*math.sin(a),a))
            else:
                g=math.copysign(1,s[2]); b=a+s[2]*u; P.append((x+g*s[1]*(math.sin(b)-math.sin(a)),y-g*s[1]*(math.cos(b)-math.cos(a)),b))
        if s[0]=='l': x+=s[1]*math.cos(a); y+=s[1]*math.sin(a)
        else: g=math.copysign(1,s[2]); b=a+s[2]; x+=g*s[1]*(math.sin(b)-math.sin(a)); y-=g*s[1]*(math.cos(b)-math.cos(a)); a=b
    P.append((x,y,a)); P=np.array(P); return P[:,:2],np.stack([-np.sin(P[:,2]),np.cos(P[:,2])],1)
def ribbon(c,P,N,d,w,a,b,col):
    n=len(P)-1; i,j=a*n,b*n
    if j-i<.5: return
    k=np.concatenate([[i],np.arange(math.floor(i)+1,math.ceil(j)),[j]]); ix=np.arange(n+1)
    p=np.stack([np.interp(k,ix,P[:,q]) for q in(0,1)],1); m=np.stack([np.interp(k,ix,N[:,q]) for q in(0,1)],1)
    strip(c,p+m*(d-w/2),p+m*(d+w/2),col)

# ---- comets: every line runs in with a glowing, wiggling tip, then swells to full size ----
THIN,NEAR=2.6,3.0                                 # thread width and spacing before it grows
def growth(t,t0,i,d=1.7): return smooth((t-t0-.05*abs(i-2))/d)
def comet(c,P,N,d,w,head,t,i,wig,settle,col,a=0,b=1,scale=None,back=0,glow=True,G=1):
    """Draw the line up to `head` (0..1 along the path) between a and b."""
    n=len(P)-1; st=np.hypot(*(P[1]-P[0])); hi=min(b,head,1)
    if (hi-a)*n<.5: return
    k=np.concatenate([[a*n],np.arange(math.floor(a*n)+1,math.ceil(hi*n)),[hi*n]]); ix=np.arange(n+1)
    f=lambda A,k:np.stack([np.interp(k,ix,A[:,q]) for q in(0,1)],1)
    sc=(lambda k:np.ones_like(k)) if scale is None else (lambda k:scale(k/n))
    tip=np.sin(np.pi/2*np.clip((head*n-k)*st/170,0,1))**.75; tip=tip+(1-tip)*settle
    near=np.sign(d)*abs(i-2)*NEAR
    off=lambda k:near+(d*sc(k)-near)*G+8*wig*np.sin(-k*st/88+t*8+i*.7)
    p,m=f(P,k),f(N,k); o=off(k)[:,None]; h=((THIN/2+(w/2*sc(k)-THIN/2)*G+back*G)*tip)[:,None]
    strip(c,p+m*(o-h),p+m*(o+h),BG if back else col)
    if glow and not back and head<=min(b,1) and settle<1:
        q=np.array([head*n]); x,y=(f(P,q)+f(N,q)*off(q)[:,None])[0]; v=1-settle
        g=cairo.RadialGradient(x,y,0,x,y,26); g.add_color_stop_rgba(0,*mix(col,WHITE,.5),.75*v); g.add_color_stop_rgba(1,*col,0)
        c.set_source(g); c.arc(x,y,26,0,TAU); c.fill(); disc(c,x,y,3.6,mix(col,WHITE,.85),v)
def bezier(*p,n=700):
    p=np.array(p,float); q=np.linspace(0,1,n)[:,None]
    P=(1-q)**3*p[0]+3*(1-q)**2*q*p[1]+3*(1-q)*q*q*p[2]+q**3*p[3]
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.arange(0,L[-1],3.0); P=np.stack([np.interp(u,L,P[:,j]) for j in(0,1)],1)
    D=np.gradient(P,axis=0); D/=np.hypot(*D.T)[:,None]; return P,np.stack([-D[:,1],D[:,0]],1)
def rush(t,delay,dur,pw=1.6): return max(0,(t-delay)/dur)**pw
def pop(t,t0,d=.55):                              # a star lighting up: quick, tiny overshoot
    x=(t-t0)/d; return 0 if x<=0 else 1 if x>6 else 1-math.exp(-5*x)*math.cos(5*x)
def bigstar(c,x,y,r,v):
    if v<=0: return
    g=cairo.RadialGradient(x,y,0,x,y,r*1.5); g.add_color_stop_rgba(0,*WHITE,.22*min(1,v)); g.add_color_stop_rgba(1,*WHITE,0)
    c.set_source(g); c.arc(x,y,r*1.5,0,TAU); c.fill(); c.set_source_rgb(*WHITE); star4(c,x,y,r*v)

# ---- switchback: a big S-bend, centre line leading ----
SB=path(-60,790,0,[('l',580),('a',260,-math.pi/2),('a',260,math.pi/2),('l',600)])
def switchback(c,t):
    wig=1-smooth((t-1.4)/1.3)
    for i,col in enumerate(STR): comet(c,*SB,(i-2)*50,40,rush(t,.1+.07*abs(i-2),1.6),t,i,wig,0 if t<3 else 1,col,G=growth(t,1.65,i))

# ---- loop: the lines chase each other round the patch ----
LP=path(-60,810,0,[('l',1000),('a',280,-math.pi),('a',280,-math.pi),('l',720)])
_L=[1000,math.pi*280,math.pi*280,720]; MID=(_L[0]+_L[1])/sum(_L)
def loop(c,t):
    e=[rush(t,.1+.07*i,1.95,1.35) for i in range(5)]; wig=1-smooth((t-1.8)/1.3); z=0 if t<3.6 else 1; g=[growth(t,2.1,i) for i in range(5)]
    for a,b in((0,MID+.002),(MID,1)):
        if a:
            for i in range(5): comet(c,*LP,(i-2)*52,42,e[i],t,i,wig,z,None,a,b,back=10,G=g[i])
        for i,col in enumerate(STR): comet(c,*LP,(i-2)*52,42,e[i],t,i,wig,z,col,a,b,G=g[i])

# ---- starbound: the stripes narrow into a course for a distant star ----
SX,SY=1215,255
BD=bezier((-130,850),(560,960),(900,640),(SX,SY))
def starbound(c,t):
    wig=1-smooth((t-1.3)/1.0); sc=lambda u:2.25*(1-u)**1.15+.03
    for i,col in enumerate(STR): comet(c,*BD,(i-2)*50,40,min(1,rush(t,.1+.08*abs(i-2),1.7)),t,i,wig*.8,smooth((t-1.75)/.5),col,scale=sc,G=growth(t,1.85,i))
    bigstar(c,SX,SY,74,pop(t,1.72))

# ---- starmap: five routes peel away, each to its own star ----
def _route(i,turn,yend,xend):
    y0=520+(i-2)*46; dy=yend-y0
    if not turn: return path(-60,y0,0,[('l',xend+60)]),(xend,y0)
    g=math.copysign(math.pi/4,dy); r=95; q=2*r*(1-math.cos(math.pi/4)); dg=(abs(dy)-q)/math.sin(math.pi/4)
    x=turn+2*r*math.sin(math.pi/4)+dg*math.cos(math.pi/4)
    return path(-60,y0,0,[('l',turn+60),('a',r,g),('l',dg),('a',r,-g),('l',xend-x)]),(xend,yend)
RT=[_route(0,400,165,930),_route(1,560,325,1200),_route(2,0,0,1370),_route(3,560,715,1090),_route(4,400,875,800)]
def starmap(c,t):
    wig=1-smooth((t-1.3)/1.1)
    for i,(rt,node) in enumerate(RT):
        dl=.1+.13*abs(i-2); hd=min(1,smooth((t-dl)/1.9)*1.0); comet(c,*rt,0,30,hd,t,i,wig,smooth((t-dl-1.6)/.4),STR[i],G=growth(t,2.0,i,1.4))
        v=pop(t,dl+1.6)
        if v>0: disc(c,*node,44*v,STR[i]); disc(c,*node,(40-9*growth(t,2.0,i,1.4))*v,BG); c.set_source_rgb(*WHITE); star4(c,*node,24*v)

# ---- armillary: open rings turning about a star ----
def _ring(i): 
    r=150+i*62; a0=math.radians(-60+i*47); g=1 if i%2==0 else -1; sweep=math.radians(286)
    return path(780+r*math.cos(a0),520+r*math.sin(a0),a0+g*math.pi/2,[('a',r,g*sweep)])
AR=[_ring(i) for i in range(5)]
def armillary(c,t):
    wig=1-smooth((t-1.7)/1.1)
    for i,rg in enumerate(AR):
        dl=.1+.14*i; comet(c,*rg,0,40,smooth((t-dl)/1.9),t,i,wig,smooth((t-dl-1.6)/.4),STR[4-i],G=smooth((t-2.15-.07*i)/1.4))
    bigstar(c,780,520,84,pop(t,.15,.7))

# ---- ascent: two halves climb and meet at the summit ----
_a=math.pi/3; AS=path(780-147.2-883*.5,415+883*math.sin(_a),-_a,[('l',883),('a',170,2*_a),('l',883)])
AR2=(AS[0][::-1],-AS[1][::-1])
def ascent(c,t):
    wig=1-smooth((t-1.45)/1.1)
    for i,col in enumerate(STR):
        h=.503*min(1,rush(t,.1+.05*i,1.6,1.5)); z=smooth((t-1.6-.05*i)/.4); G=growth(t,1.95,i)
        for (P,N),g in((AS,1),(AR2,-1)): comet(c,P,N,g*(i-2)*60,46,h,t,i,g*wig,z,col,G=G)
    bigstar(c,780,95,58,pop(t,2.95))

# ==== more variations ====
def curve(x,y):
    P=np.stack([x,y],1).astype(float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.arange(0,L[-1],3.0)
    P=np.stack([np.interp(u,L,P[:,j]) for j in(0,1)],1); D=np.gradient(P,axis=0); D/=np.hypot(*D.T)[:,None]; return P,np.stack([-D[:,1],D[:,0]],1)
def bundle(c,t,pn,pitch,w,dur,grow,delay=.1,gap=.06,pw=1.5,edge=0,wig0=1.4,a=0,b=1,flip=1,scale=None,settle=None):
    """All five stripes along one path; edge>0 adds a black border where it crosses over something."""
    wig=1-smooth((t-wig0)/1.3); z=(0 if t<grow+1.2 else 1) if settle is None else smooth((t-settle)/.4)
    J=[(i,rush(t,delay+gap*abs(i-2),dur,pw) if settle is None else min(1,rush(t,delay+gap*abs(i-2),dur,pw)),growth(t,grow,i)) for i in range(5)]
    for bk in ((edge,0) if edge else (0,)):
        for i,h,g in J: comet(c,*pn,flip*(i-2)*pitch,w,h,t,i,wig,z,STR[i],a+(.003 if bk else 0),b-(.005 if bk else 0),back=bk,G=g,scale=scale)

XA=path(-150,955,-.576,[('l',2150)]); XB=path(-150,85,.576,[('l',2150)])
def crossing(c,t): bundle(c,t,XB,48,38,1.6,1.7,delay=.3); bundle(c,t,XA,48,38,1.6,1.7,edge=12)

SL=path(1640,270,math.pi,[('l',1080),('a',250,-math.pi),('l',1120)])
def slingshot(c,t): bundle(c,t,SL,50,40,1.7,1.8,pw=1.35,flip=-1)

CS=path(150,-60,math.pi/2,[('l',190)]+[('a',130,-math.pi/2),('l',150),('a',130,math.pi/2),('l',50)]*3+[('l',300)])
def cascade(c,t): bundle(c,t,CS,41,33,1.8,1.9,pw=1.3,flip=-1)

def _ell(i):
    q=np.linspace(0,TAU+.03,1200)+i*1.3; r=i*math.pi/5; x,y=430*np.cos(q),140*np.sin(q); return curve(780+x*math.cos(r)-y*math.sin(r),520+x*math.sin(r)+y*math.cos(r))
OB=[_ell(i) for i in range(5)]
def orbitals(c,t):
    wig=1-smooth((t-1.6)/1.1)
    for i,pn in enumerate(OB):
        dl=.1+.1*i
        for bk in(9,0): comet(c,*pn,0,24,smooth((t-dl)/1.9),t,i,wig,smooth((t-dl-1.6)/.4),STR[i],.004 if bk else 0,.992 if bk else 1,back=bk,G=smooth((t-2.1-.06*i)/1.4))
    bigstar(c,780,520,66,pop(t,.15,.7))

_th=np.linspace(0,TAU*3.45,5000); _r=1050*np.exp(-.115*_th); GW=curve(860+_r*np.cos(_th+2.4),500+_r*np.sin(_th+2.4)); _gr=np.hypot(GW[0][:,0]-860,GW[0][:,1]-500)
def gravitywell(c,t):
    u=np.linspace(0,1,len(_gr)); f=_gr/530*np.minimum(1,((1-u)/.10))**.8
    bundle(c,t,GW,50,41,2.0,2.05,pw=.8,scale=lambda q:np.interp(q,u,f)+.01,settle=1.9)

_x=np.linspace(-60,1620,1500); SG=[curve(_x,520+(i-2)*72+84*np.sin((_x-780)/51)*np.exp(-((_x-780)/330)**2)) for i in range(5)]
def signal(c,t):
    wig=1-smooth((t-1.4)/1.2)
    for i,pn in enumerate(SG): comet(c,*pn,0,28,rush(t,.1+.08*abs(i-2),1.6,1.4),t,i,wig,0 if t<3 else 1,STR[i],G=growth(t,1.7,i))

BC=[path(250,800,math.radians(-70+17*i),[('l',1750)]) for i in range(5)]
def beacon(c,t):
    wig=1-smooth((t-1.3)/1.1)
    for i,pn in enumerate(BC): comet(c,*pn,0,400,rush(t,.45+.06*abs(i-2),1.4,1.3),t,i,wig,0 if t<3.2 else 1,STR[i],scale=lambda u:u+.004,G=growth(t,1.75,i))
    bigstar(c,250,800,80,pop(t,.12,.7))

HE=[curve(_x,500+185*np.sin(TAU*(_x/980+i/5))) for i in range(5)]
def helix(c,t):
    wig=1-smooth((t-1.5)/1.2); n=64; seg=[]
    for i,(P,N) in enumerate(HE):
        for j in range(n):
            m=min(len(P)-1,int((j+.5)/n*len(P))); seg.append((math.cos(TAU*(P[m,0]/980+i/5)),i,j))
    for z,i,j in sorted(seg):
        h=rush(t,.1+.06*i,1.65,1.4); a,b=j/n,min(1,(j+1)/n+.004)
        if h<=a: continue
        for bk in(8,0): comet(c,*HE[i],0,40,h,t,i,wig,0 if t<3.2 else 1,STR[i],max(0,a-(.001 if bk else .004)),b-(.003 if bk else 0),back=bk,G=growth(t,1.75,i))

_f=math.asin(215/400); _l=2*math.sqrt(400**2-215**2)
INF=path(165,520,-math.pi/2,[('a',215,math.pi/2+_f),('l',_l),('a',215,-(math.pi+2*_f)),('l',_l),('a',215,math.pi/2+_f+.02)])
_s=215*(math.pi/2+_f)+_l+215*(math.pi/2+_f); IM=_s/(2*_s)
def infinity(c,t):
    kw=dict(pw=1.15,settle=2.0,wig0=1.6)
    bundle(c,t,INF,40,32,1.95,2.1,a=0,b=IM+.002,**kw)
    if t>.6: bundle(c,t,INF,40,32,1.95,2.1,a=IM,b=1,edge=10,**kw)
    bigstar(c,1180,520,62,pop(t,1.25,.7))

_M=[(40,470,430,0),(-60,760,620,2),(330,700,520,4),(150,980,700,1),(620,420,470,3),(560,900,560,0),(1020,700,480,2),(900,300,380,1),(880,1000,260,4),(480,190,250,3)]
MT=[path(x,y,-.61,[('l',l)]) for x,y,l,_ in _M]
def meteors(c,t):
    wig=1-smooth((t-1.3)/1.0)
    for j,((x,y,l,k),pn) in enumerate(zip(_M,MT)):
        dl=.1+.13*((j*7)%10); g=smooth((t-1.95-.04*j)/1.3); v=pop(t,dl+1.0)
        comet(c,*pn,0,34,smooth((t-dl)/1.15),t,j,wig*.8,smooth((t-dl-.95)/.35),STR[k],scale=lambda u:.06+.94*u,G=g)
        hx_,hy_=pn[0][-1]; disc(c,hx_,hy_,17*g,STR[k])
        if v>0: c.set_source_rgb(*WHITE); star4(c,hx_,hy_,(15+15*g)*v)

def _ridge(i):
    r=np.random.default_rng(40+i); y=np.zeros_like(_x)
    for _ in range(5): y+=r.uniform(50,135)*np.exp(-((_x-r.uniform(60,1500))/r.uniform(85,150))**2)
    return curve(_x,560+i*98-y*(1-.10*i)+13*np.sin(_x/125+i*1.9))
RG=[_ridge(i) for i in range(5)]
def ridgeline(c,t):
    wig=1-smooth((t-1.5)/1.2)
    for i,(P,N) in enumerate(RG):
        h=rush(t,.1+.1*i,1.6,1.4); n=int(min(1,h)*(len(P)-1)); g=growth(t,1.9,i)
        if n>3 and g>0:                          # nearer ridges hide the ones behind
            q=P[:n+1]; c.set_source_rgba(*BG,min(1,g*3)); c.move_to(q[0,0],H+10)
            for v in q[::4]: c.line_to(*v)
            c.line_to(q[-1,0],q[-1,1]); c.line_to(q[-1,0],H+10); c.close_path(); c.fill()
        comet(c,P,N,0,50,h,t,i,wig,0 if t<3.4 else 1,STR[i],back=9,G=g); comet(c,P,N,0,50,h,t,i,wig,0 if t<3.4 else 1,STR[i],G=g)

LEN={'stripes':4.8,'switchback':3.9,'loop':4.4,'starbound':4.2,'starmap':4.2,'armillary':4.4,'ascent':4.7,'crossing':4.1,'slingshot':4.1,'cascade':4.2,'orbitals':4.4,'gravitywell':4.4,
     'signal':4.0,'beacon':4.2,'helix':4.1,'infinity':4.5,'meteors':4.2,'ridgeline':4.3}; _c={}
def frame(a):
    name,t,sw=a; sh=sw*2//3
    if (name,sw) not in _c: _c[name,sw]=space(name,sw,sh)
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,sw,sh); c=cairo.Context(s); c.set_source_surface(_c[name,sw]); c.paint(); c.scale(sw/W,sh/H)
    globals()[name](c,t); s.flush(); return bytes(s.get_data())
def still(name,out,t=99,sw=3744): cairo.ImageSurface.create_for_data(bytearray(frame((name,t,sw))),cairo.FORMAT_RGB24,sw,sw*2//3).write_to_png(out)
def intro(name,out,sw=2496,procs=2):
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{sw}x{sw*2//3}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','3','-preset','fast','-crf','17','-movflags','+faststart','-an',out],stdin=subprocess.PIPE)
    A=[(name,i/FPS,sw) for i in range(int(LEN[name]*FPS)+1)]
    with Pool(procs) as P:
        for i in range(0,len(A),12):            # small batches keep memory flat
            for b in P.map(frame,A[i:i+12],chunksize=2): ff.stdin.write(b)
    ff.stdin.close(); assert ff.wait()==0
if __name__=='__main__': {'still':still,'intro':intro}[sys.argv[1]](sys.argv[2],sys.argv[3])
