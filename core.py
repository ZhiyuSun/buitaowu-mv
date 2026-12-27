from scenes import *
import re
from config import LRC,EQ as EQ_FILE,need
FPS=30; B=60/118; T0=.05+B; NF=6400
def bt(t): return (t-T0)/B
def tb(b): return T0+b*B
EQ=np.load(need(EQ_FILE,'先运行 python3 analyze.py'))
def eq(b,j): n=max(0,min(NF-1,int(tb(b)*FPS))); return float(EQ[n,j%14])
clamp=lambda x,a=0.,z=1.:max(a,min(z,x))
def eo(x): x=clamp(x); return 1-(1-x)**3
def eio(x): x=clamp(x); return x*x*(3-2*x)
def ein(x): x=clamp(x); return x**3
def back(x,s=1.5):
    if x<=0: return 0
    if x>=1: return 1
    x-=1; return 1+(s+1)*x**3+s*x*x
def pul(b,k=4): return math.exp(-k*(b%1))
def cam(cv,z=1,cx=W/2,cy=H/2,rot=0,ax=W/2,ay=H/2): cv.translate(ax,ay); cv.rotate(rot); cv.scale(z,z); cv.translate(-cx,-cy)
def tri(b): return math.sin(math.pi*b)
# ---- lyrics straight from the user's LRC ----
LY=[]
for l in open(need(LRC,'把歌词放到 assets/lyrics.lrc，或设置 MV_LRC'),encoding='utf-8'):
    m=re.match(r'\[(\d+):([\d.]+)\](.*)',l)
    if m: LY.append((bt(int(m[1])*60+float(m[2])),m[3].strip()))
def lend(i): return min(LY[i+1][0] if i+1<len(LY) else 1e9,LY[i][0]+9.0)
MUTE=[False]
def cur(b,a,z):
    if MUTE[0]: return None
    for i in range(z,a-1,-1):
        if b>=LY[i][0]-.3: return i if b<lend(i)+.1 else None
TILE=[('yellow','ink'),('pink','brickd'),('mint','green'),('sky','cobalt'),('cream','brick'),('orange','cream')]
def glyph(cv,ch,x,y,s,c,name='black'):
    f=skia.Font(face(name),s); f.setEdging(skia.Font.Edging.kAntiAlias); w=f.measureText(ch); cv.drawString(ch,x-w/2,y+s*.36,f,fill(c))
def layout(t,s,gap,sp=.5):
    xs=[];x=0
    for ch in t:
        if ch in ' \u3000': x+=s*sp; continue
        xs.append((ch,x+s/2)); x+=s+gap
    x-=gap; return [(c,q-x/2) for c,q in xs],x
def anim(i,j,b,n):
    b0,_=LY[i]; e=lend(i); q=back((b-(b0-.30)-.07*j)/.45,2.2); o=ein((b-(e-.45))/.45); return q,o
def tiles(cv,i,b,cx=960,y=975,s=112,gap=16,mx=1720,off=0,vert=False,cols=TILE,dark=False):
    if i is None: return
    L,w=layout(LY[i][1],s,gap); k=min(1,mx/w); 
    for j,(ch,x) in enumerate(L):
        q,o=anim(i,j,b,len(L)); 
        if q<=0 or o>=1: continue
        bob=-9*pul(b)*((j+int(math.floor(b)))%2==0); a,f=cols[(j+i*2+off)%len(cols)]
        cv.save()
        if vert: cv.translate(cx+bob,y+x*k)
        else: cv.translate(cx+x*k,y+bob+o*150)
        cv.scale(q*k*(1-o*.3),q*k*(1-o*.3)); cv.rotate(2.2*tri(b+j)*(1 if j%2 else -1))
        rect(cv,-s/2-2,-s/2+5,s+18,s+16,'ink',.30,8); rect(cv,-s/2-7,-s/2-7,s+14,s+14,'cream',1,9); rect(cv,-s/2,-s/2,s,s,a,1,5); cv.save(); cv.clipRRect(rrect(-s/2,-s/2,s,s,5),True); cv.drawPath(poly([(-s*.08,-s/2),(s*.08,-s/2),(s*.5,s*.5),(-s*.5,s*.5)]),fill('white',.22)); cv.restore()
        glyph(cv,ch,0,0,s*.80,f); rect(cv,-s/2-13,s/2+7,s+26,9,mix('cream','ink',.18),1,3); cv.restore()
def washing(cv,i,b,y=150,s=1.62,cx=960,sway=7):
    """lyric printed on a line of T-shirts"""
    if i is None: return
    L,w=layout(LY[i][1],128*s/1.62,14); cv.drawPath(smooth([(-40,y-34),(480,y-6),(960,y+2),(1440,y-6),(1960,y-34)],False),line('ink',7))
    for j,(ch,x) in enumerate(L):
        q,o=anim(i,j,b,len(L)); 
        if q<=0 or o>=1: continue
        X=cx+x; Y=y+2-abs(X-960)/960*22; cv.save(); cv.translate(X,Y-o*0); cv.rotate(sway*math.sin(math.pi*b*.5+j*.5)*(.6+.4*pul(b,3))+o*70); cv.scale(q*s,q*s*(1-.4*o)); a,f=TILE[(j+i)%6]
        cv.drawPath(smooth([(-24,-4),(-10,2),(10,2),(24,-4),(46,14),(35,30),(26,24),(26,82),(-26,82),(-26,24),(-35,30),(-46,14)],True,.25),fill(a)); rect(cv,-20,-9,6,15,'brick',1,2); rect(cv,14,-9,6,15,'brick',1,2); glyph(cv,ch,0,46,47,f); cv.restore()
def films(cv,i,b,y=950,s=118,cx=960):
    """lyric on clipped x-ray films"""
    if i is None: return
    L,w=layout(LY[i][1],s,12); k=min(1,1740/w)
    for j,(ch,x) in enumerate(L):
        q,o=anim(i,j,b,len(L)); 
        if q<=0 or o>=1: continue
        cv.save(); cv.translate(cx+x*k,y+o*170-8*pul(b)*((j+int(b))%2)); cv.rotate((j*37%7-3)*1.1+2*tri(b+j)); cv.scale(q*k,q*k); rect(cv,-s/2+5,-s/2+8,s,s*1.14,'ink',.35,10); rect(cv,-s/2,-s/2,s,s*1.14,0x0B1C55,1,10); cv.drawRRect(rrect(-s/2,-s/2,s,s*1.14,10),line('mint',4)); glyph(cv,ch,0,s*.07,s*.78,'cream'); rect(cv,-17,-s/2-9,34,16,'yellow',1,4); cv.restore()
def fus(cv,i,b,y=150,s=104,cx=960,split=0):
    """lyric on red New-Year diamonds"""
    if i is None: return
    L,w=layout(LY[i][1],s*1.32,6); k=min(1,1760/w)
    if split: n=len(L)//2; L=[(c,x-split if j<n else x+split) for j,(c,x) in enumerate(L)]
    for j,(ch,x) in enumerate(L):
        q,o=anim(i,j,b,len(L)); 
        if q<=0 or o>=1: continue
        cv.save(); cv.translate(cx+x*k,y-o*200); cv.drawLine(0,-400,0,-s*.8,line('ink',4)); cv.rotate(5*math.sin(math.pi*b*.5+j*.6)); cv.scale(q*k,q*k); cv.save(); cv.rotate(45); rect(cv,-s/2+5,-s/2+5,s+4,s+4,'ink',.3,4); rect(cv,-s/2,-s/2,s,s,'brick',1,4); cv.drawRRect(rrect(-s/2+7,-s/2+7,s-14,s-14,2),line('yellow',4)); cv.restore(); glyph(cv,ch,0,0,s*.72,'cream' if j%2 else 'yellow'); cv.restore()
# ---- dance engine ----
def blend(a,b,t):
    p=lerp(a,b,t)
    for u,f in(('la','lf'),('ra','rf')):
        ea=(a[f]-a[u]+180)%360-180; eb=(b[f]-b[u]+180)%360-180; p[f]=p[u]+ea+(eb-ea)*t
    return p
F=flip
def S(*n): # 'hipR','-hipR'
    return [F(P[k[1:]]) if k[0]=='-' else P[k] for k in n]
HOOK=S('hipR','-hipR','hipR','-hipR','point','-point','shrug','shrug2')
MOVE1=S('twist','-twist','kick','-kick','spin','drop','pump','-pump')
MOVE2=S('robot','-robot','robot','-robot','runA','-runA','drop','hopup')
MOVE3=S('slide','-slide','wave','-wave','point','spin','-point','hopup')
MOVE4=S('fan','-fan','fan','-fan','clap','drop','clap','spin')
CH=HOOK+MOVE1+HOOK+MOVE2+HOOK+MOVE3+HOOK+MOVE4
SOLO=[S('hipR','-hipR','point','spin','runA','-runA','drop','hopup'), S('fan','-fan','fan','-fan','split','up','clap','spin'), S('scoot','scoot','-scoot','-scoot','jump','drop','scoot','-scoot'),
      S('kick','-kick','spin','up','twist','-twist','kick','-kick'), S('tai','tai','-tai','-tai','tai','-tai','drop','drop'), S('robot','-robot','robot','robot','-robot','robot','air','air'),
      S('jump','hopup','jump','hopup','wave','-wave','spin','clap'), S('air','air','-air','kick','air','split','up','spin')]
def dance(b,seq=CH,amp=1.0,lead=.42):
    i=math.floor(b+lead); f=(b+lead-i)/(lead+.16); a,c=seq[(i-1)%len(seq)],seq[i%len(seq)]; e=back(f); p=blend(a,c,e); g=b%1
    p['spin']=360*c['spin']*eio(f*.92) if c['spin'] and f<1.08 else 0
    p['y']+=.13*amp*math.exp(-5*g)*(1 if g<.9 else 0)-.10*amp*math.sin(math.pi*clamp((g-.45)/.55)); p['y']=max(p['y'],-3.02) if p['ly']>-.5 or p['ry']>-.5 else p['y']
    h=c['hop']*4*clamp(f)*(1-clamp(f)); p['y']-=h; p['ly']-=h*.9; p['ry']-=h*.9
    p['head']+=7*tri(b); return p
def twitch(b,k=1.,ph=0): # stiff body, traitorous shoulders
    p=dict(P['still']); g=pul(b+ph,5); p['sh']=.20*k*g; p['head']=4*k*tri(b); p['hip']=3*k*tri(b); p['x']=.05*k*tri(b); return p
def walk(b,d=1): # sidestep travel
    p=blend(P['step'],F(P['runA']) if d>0 else P['runA'],.5+.5*math.cos(math.pi*b)); p['y']-=.08*abs(math.sin(math.pi*b)); p['turn']=26*d; p['head']+=6*tri(b); return p
def sweat(cv,x,y,s,b,n=3):
    for k in range(n):
        u=(b*.5+k/n)%1; sd=1 if k%2 else -1; cv.save(); cv.translate(x+sd*(s*.62+u*s*.5),y-s*.5+u*u*s*1.2); cv.rotate(-sd*25); cv.drawPath(smooth([(0,-s*.13),(s*.07,s*.03),(0,s*.10),(-s*.07,s*.03)]),fill('white',.95*(1-u))); cv.restore()
def phoneglow(cv,J,s,x,y,a=1.):
    hx,hy=(J['lw'][0]+J['rw'][0])/2*s+x,(J['lw'][1]+J['rw'][1])/2*s+y; cv.save(); cv.translate(hx,hy); g=skia.GradientShader.MakeRadial((0,-s*.6),s*2.0,[col('sky',.75*a),col('sky',0)]); cv.drawCircle(0,-s*.6,s*2.0,skia.Paint(Shader=g,BlendMode=skia.BlendMode.kPlus if False else skia.BlendMode.kSrcOver)); rect(cv,-s*.24,-s*.44,s*.48,s*.80,'ink',1,s*.08); cv.drawCircle(-s*.12,-s*.32,s*.05,fill('sky')); cv.restore(); return hx,hy
def bubble(cv,x,y,s,kind='smile',c='yellow',rot=0):
    cv.save(); cv.translate(x,y); cv.rotate(rot); cv.scale(s,s); cv.drawCircle(3,4,30,fill('ink',.25)); cv.drawCircle(0,0,30,fill(c)); cv.drawCircle(0,0,30,line('ink',4))
    if kind=='smile':
        for q in(-1,1): cv.drawArc(skia.Rect.MakeXYWH(q*10-6,-12,12,12),200,140,False,line('ink',4))
        m=skia.Path(); m.moveTo(-15,3); m.lineTo(15,3); m.quadTo(12,20,0,20); m.quadTo(-12,20,-15,3); cv.drawPath(m,fill('ink'))
    elif kind=='heart': cv.drawPath(smooth([(0,16),(-16,0),(-10,-13),(0,-5),(10,-13),(16,0)]),fill('brick'))
    elif kind=='flat': cv.drawLine(-12,-6,-5,-6,line('ink',4)); cv.drawLine(5,-6,12,-6,line('ink',4)); cv.drawLine(-9,10,9,10,line('ink',4))
    cv.restore()
def cat(cv,x,y,s,b,c='ink'):
    cv.save(); cv.translate(x,y); cv.scale(s,s); a=22*math.sin(math.pi*b*.5); cv.drawPath(smooth([(18,-6),(34+a*.2,-10),(40+a*.5,-26),(34+a,-40)],False),line(c,7))
    cv.drawPath(smooth([(-16,0),(-15,-24),(-7,-38),(7,-38),(16,-22),(20,0)]),fill(c)); hx=2.2*tri(b); cv.drawCircle(hx,-46,13,fill(c)); cv.drawPath(poly([(hx-12,-50),(hx-10,-66),(hx-2,-57)]),fill(c)); cv.drawPath(poly([(hx+12,-50),(hx+10,-66),(hx+2,-57)]),fill(c))
    for q in(-5,5): cv.drawCircle(hx+q,-47,2.4,fill('yellow'))
    cv.restore()
def confetti(cv,b,n=150,seed=3,v0=.05,a=1):
    r=random.Random(seed)
    for i in range(n):
        x=r.random()*W; y0=r.random(); v=v0+.06*r.random(); w=r.random(); y=((y0+v*b)%1.1-.05)*H; cv.save(); cv.translate(x+26*math.sin(b*.9+i),y); cv.rotate(r.random()*180+b*60*(w-.3)); cv.scale(1,math.cos(b*2+i)); rect(cv,-9,-5,18,10,r.choice(['brick','cobalt','mint','cream','white','green','yellow']),a); cv.restore()
def firework(cv,x,y,u,r,c,seed=0,n=26):
    if not 0<u<1: return
    q=1-(1-u)**3; rr=random.Random(seed)
    for k in range(n):
        a=2*math.pi*k/n+rr.random()*.12; m=r*(.72+.28*rr.random()); x1,y1=x+math.cos(a)*m*q,y+math.sin(a)*m*q+60*u*u; f=clamp(q-.28*(1-u)); x0,y0=x+math.cos(a)*m*f,y+math.sin(a)*m*f+60*u*u
        g_=.22+.78*clamp(u/.16); cv.drawLine(x0,y0,x1,y1,line(c,(7*(1-u)+1.5)*g_)); cv.drawCircle(x1,y1,(8*(1-u)+2)*g_*g_,fill('cream'))
PAT={}
def facade_px(cv,colf,signs=1,b=0,sky='cobalt',body='dark',red=True,skip=None):
    """distant giant block: 54x32 windows; colf(r,c,rng)->color or None"""
    cv.clear(col(sky)); cv.drawCircle(1700,150,86,fill('cream'))
    for i,(x,w,h) in enumerate([(-20,130,520),(1800,140,640)]): 
        rect(cv,x,H-h,w,h,mix(sky,'ink',.5))
        for k in range(48): rect(cv,x+14+(k%4)*30,H-h+20+(k//4)*48,18,26,'yellow' if k%7==3 else sky,.9 if k%7==3 else .35)
    x0=(W-54*31)/2; y0=44; rect(cv,x0-20,y0-22,54*31+40,H+400,body); rect(cv,x0-30,y0-30,54*31+60,16,'brick'); rng=random.Random(4); base=mix(body,'plum',.42); base2=mix(body,'plum',.75)
    for r in range(33):
        for c in range(54):
            x,y=x0+c*31+2.5,y0+r*32+2; v=colf(r,c,rng); z=rng.random(); z2=rng.random(); z3=rng.random()
            if v is not None:
                rect(cv,x,y,26,25,v)
                if z<.16: cv.drawCircle(x+13,y+10.5,4,fill('dark')); rect(cv,x+8,y+14.5,10,10.5,'dark',1,3)
            else: rect(cv,x,y,26,25,base if z2>.12 else base2)
            if z3<.05: rect(cv,x+5,y+25,15,8,mix('plum','cream',.45),1,1)
    if red: # room 1807
        x,y=x0+51*31+2.5,y0+29*32+2; rect(cv,x-3,y-3,32,31,'brick'); d=2.2*tri(b); cv.drawCircle(x+13+d,y+9,4.5,fill('cream')); rect(cv,x+8+d*.5,y+14,10,11,'cream',1,3); cv.drawLine(x+13+d,y+16,x+5,y+9+3*tri(b*1),line('cream',2.5)); cv.drawLine(x+13+d,y+16,x+22,y+9-3*tri(b),line('cream',2.5))
RED=((W-54*31)/2+51*31+15.5,44+29*32+14.5)
_px={}
def px(t):
    if t not in _px: _px[t]=pixels(t)
    return _px[t]
def vsign(cv,x,y,t,b,b0,c='brick',s=40):
    ch=[k for k in t]; q=back((b-b0)/.6)
    if q<=0: return
    h=len(ch)*s*1.12+28; cv.save(); cv.translate(x,y); cv.scale(q,q); rect(cv,-s*.75,0,s*1.5,h,c,1,8); cv.drawRRect(rrect(-s*.75+5,5,s*1.5-10,h-10,5),line('cream',3))
    for j,k in enumerate(ch): glyph(cv,k,0,14+s*.56+j*s*1.12,s*.86,'cream')
    cv.restore()
def clockface(cv,x,y,r,b):
    m=(b/352)*60; cv.drawCircle(x,y,r,fill('cream')); cv.drawCircle(x,y,r,line('ink',r*.13)); a=R((23+m/60)*30); cv.drawLine(x,y,x+math.sin(a)*r*.52,y-math.cos(a)*r*.52,line('ink',r*.13)); a=R(m*6); cv.drawLine(x,y,x+math.sin(a)*r*.74,y-math.cos(a)*r*.74,line('brick',r*.09))
def living(cv,b,jolt=0,sofa=True,lamp=True,ckx=1640):
    cv.clear(col('cobalt')); rect(cv,-600,880,W+1200,400,mix('cobalt','ink',.45)); 
    if lamp: cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((980,520),900,[col('sky',.55),col('sky',0)])))
    rect(cv,130,110,330,430,'ink',r=8); rect(cv,146,126,298,398,'night'); rect(cv,196,210,200,314,mix('night','cobalt',.6))
    for i in range(20): rect(cv,214+(i%4)*44,232+(i//4)*58,28,36,'yellow',.95 if (i*7+int(b//8))%5==0 else .13)
    rect(cv,291,126,8,398,'ink'); clockface(cv,ckx,240-jolt*.7,92,b)
    if sofa:
        cv.save(); cv.translate(0,-jolt); so='plum'; rect(cv,420,540,1080,310,so,r=60); rect(cv,470,700,980,190,mix(so,'pink',.25),r=36); rect(cv,360,640,150,270,mix(so,'ink',.2),r=54); rect(cv,1410,640,150,270,mix(so,'ink',.2),r=54); rect(cv,420,890,60,40,'ink'); rect(cv,1440,890,60,40,'ink'); cv.restore()
def bigwall(cv,b,cols=12,rows=6,pitch=160,ph=180,getp=None,lit=None,words=None,wrow=2,y0=-10,c1='brick',c2='brickd'):
    """facade of live rooms. words=(line index) replaces one row of windows by characters"""
    rect(cv,-400,-400,W+800,H+800,c1); r_=random.Random(9)
    for r in range(rows+1): rect(cv,-400,y0+r*ph-12,W+800,9,c2)
    for r in range(rows):
        for c in range(cols):
            x,y=c*pitch+14,y0+r*ph+12; w,h=pitch-28,ph-40; k=r_.randrange(8); wl=r_.randrange(6); fl=r_.random()<.5
            on=1 if lit is None else lit(r,c); rect(cv,x-5,y-5,w+10,h+10,'cream',1,5); 
            if on>0:
                p=getp(r,c) if getp else dance(b); room(cv,x,y,w,h,wl,p,CAST[k],lamp=9*tri(b)*(1 if c%2 else -1),lit=on,sc=h*.118)
            else: rect(cv,x,y,w,h,'dark',1,3)
            rect(cv,x-8,y+h+5,w+16,7,mix('cream','ink',.12),1,2)
    if words is not None:
        t=LY[words][1]; L=[]; n=len(t); s0=(cols-n)//2
        for j,ch in enumerate(t):
            if ch in ' \u3000': continue
            q,o=anim(words,j,b,n)
            if q<=0 or o>=1: continue
            x,y=(s0+j+.5*((cols-n)%2))*pitch+pitch/2,y0+wrow*ph+12+(ph-40)/2; a,f=TILE[(j+words)%5]; w,h=pitch-6,ph-14; cv.save(); cv.translate(x,y); cv.scale(q*(1-o),q*(1+.05*pul(b)*((j+int(b))%2))); rect(cv,-w/2,-h/2,w,h,'cream',1,6); rect(cv,-w/2+7,-h/2+7,w-14,h-14,a,1,4); glyph(cv,ch,0,2,132,f); cv.restore()

def vtiles(cv,part,i,b,cx,j0,s=100,gap=14,cy=540):
    """a column of window tiles in the wall margin"""
    if i is None: return
    n=len(part); h=n*s+(n-1)*gap
    for j,ch in enumerate(part):
        q,o=anim(i,j+j0,b,n)
        if q<=0 or o>=1: continue
        a,f=TILE[(j+j0+i*2)%6]; cv.save(); cv.translate(cx,cy-h/2+s/2+j*(s+gap)-7*pul(b)*((j+int(b))%2)); cv.scale(q*(1-o),q*(1-o)); cv.rotate(2.2*tri(b+j)); rect(cv,-s/2-2,-s/2+5,s+16,s+14,'ink',.3,8); rect(cv,-s/2-7,-s/2-7,s+14,s+14,'cream',1,9); rect(cv,-s/2,-s/2,s,s,a,1,5); glyph(cv,ch,0,0,s*.8,f); cv.restore()
