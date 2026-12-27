"""Drawing kit: palette, figure rig, skeleton, poses (skia, y down, floor = 0)."""
import skia, math, os, numpy as np, random
from config import FONTS
C=dict(night=0x101B4D,cobalt=0x2340D8,brick=0xF0472E,brickd=0xC5301F,dark=0x2A1140,cream=0xFFF2DA,yellow=0xFFCB3D,
       pink=0xFF9CC2,mint=0x74DDBE,sky=0x7CB6FF,orange=0xFF8A1F,white=0xFFFFFF,ink=0x1A1030,skin1=0xF7C9A3,skin2=0xE9AE82,plum=0x6B2A7A,green=0x138A5E)
def col(c,a=1.0):
    if isinstance(c,str): c=C[c]
    return skia.Color((c>>16)&255,(c>>8)&255,c&255,int(255*a))
def mix(a,b,t):
    a=C[a] if isinstance(a,str) else a; b=C[b] if isinstance(b,str) else b
    f=lambda s:int(round(((a>>s)&255)*(1-t)+((b>>s)&255)*t)); return (f(16)<<16)|(f(8)<<8)|f(0)
def fill(c,a=1.0): return skia.Paint(AntiAlias=True,Color=col(c,a))
def line(c,w,a=1.0,cap=skia.Paint.kRound_Cap,corner=0):
    p=skia.Paint(AntiAlias=True,Color=col(c,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=cap,StrokeJoin=skia.Paint.kRound_Join)
    if corner: p.setPathEffect(skia.CornerPathEffect.Make(corner))
    return p
def poly(pts,close=True):
    p=skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p
def smooth(pts,close=True,k=.5):
    """Catmull-Rom through pts"""
    n=len(pts); p=skia.Path(); p.moveTo(*pts[0]); r=range(n if close else n-1)
    g=(lambda i:pts[i%n]) if close else (lambda i:pts[max(0,min(n-1,i))])
    for i in r:
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); s=k/3*1.0
        p.cubicTo(b[0]+(c[0]-a[0])*s,b[1]+(c[1]-a[1])*s,c[0]-(d[0]-b[0])*s,c[1]-(d[1]-b[1])*s,c[0],c[1])
    if close: p.close()
    return p
TF={}
def face(name):
    if name not in TF:
        TF[name]={'pixel':lambda:skia.Typeface.MakeFromFile(os.path.join(FONTS,'pixel.ttf')),
          'black':lambda:skia.FontMgr().matchFamilyStyle('Noto Sans CJK SC',skia.FontStyle(900,5,skia.FontStyle.kUpright_Slant)),
          'anton':lambda:skia.Typeface.MakeFromFile(os.path.join(FONTS,'Anton-Regular.ttf'))}[name]()
    return TF[name]
def text(cv,s,x,y,size,c,name='anton',align=0,a=1.0):
    f=skia.Font(face(name),size); f.setEdging(skia.Font.Edging.kAntiAlias); w=f.measureText(s)
    cv.drawString(s,x-w*align,y,f,fill(c,a)); return w
R=math.radians
def off(p,a,l): return (p[0]+l*math.sin(R(a)),p[1]+l*math.cos(R(a)))   # 0 = down, 90 = viewer's right, 180 = up
L=dict(ua=1.12,fa=1.05,th=1.42,sh=1.42,sp1=.75,sp2=.95,neck=.34,head=.60)
BASE=dict(x=0,y=-3.06,hip=0,lean=0,chest=0,head=0,turn=0,ax=0,
          la=-25,lf=-15,ra=25,rf=15, lx=-.55,ly=0,rx=.55,ry=0, lk=-1,rk=1, lt=-20,rt=20, sq=1.0, sh=0, spin=0, hop=0)
def pose(**k): d=dict(BASE); d.update(k); return d
def lerp(a,b,t): return {k:a[k]+(b[k]-a[k])*t for k in a}
def flip(p):
    q=dict(p); q['x']=-p['x']
    for k in('hip','lean','chest','head','turn','ax'): q[k]=-p[k]
    q['la'],q['ra']=-p['ra'],-p['la']; q['lf'],q['rf']=-p['rf'],-p['lf']; q['lx'],q['rx']=-p['rx'],-p['lx']; q['ly'],q['ry']=p['ry'],p['ly']
    q['lk'],q['rk']=-p['rk'],-p['lk']; q['lt'],q['rt']=-p['rt'],-p['lt']; q['spin']=-p['spin']; return q
def ik(h,f,a,b,bend):
    dx,dy=f[0]-h[0],f[1]-h[1]; d=math.hypot(dx,dy); m=(a+b)*.998
    if d>m: f=(h[0]+dx*m/d,h[1]+dy*m/d); dx,dy=f[0]-h[0],f[1]-h[1]; d=m
    c=max(-1,min(1,(a*a+d*d-b*b)/(2*a*d))); t=math.atan2(dx,dy)+math.copysign(math.acos(c)*min(1,abs(bend)),bend)
    k=(h[0]+a*math.sin(t),h[1]+a*math.cos(t))
    # keep shin length honest when |bend|<1
    e=math.hypot(f[0]-k[0],f[1]-k[1]) or 1; return k,f
def solve(p):
    J={}; h=(p['x'],p['y']); J['pel']=h
    c,s=math.cos(R(p['hip'])),math.sin(R(p['hip'])); w=.34
    J['lh']=(h[0]-w*c,h[1]-w*s); J['rh']=(h[0]+w*c,h[1]+w*s)
    m=off(h,180-p['lean'],L['sp1']); J['mid']=m; t=off(m,180-p['lean']-p['chest'],L['sp2']); J['neck']=t
    a=p['lean']+p['chest']+p['ax']; sc,ss=math.cos(R(a)),math.sin(R(a)); sw=.66*p['sq']
    J['ls']=(t[0]-sw*sc+.10*ss,t[1]-sw*ss+.14-p['sh']); J['rs']=(t[0]+sw*sc+.10*ss,t[1]+sw*ss+.14-p['sh'])
    J['hd']=off(t,180-(p['lean']+p['chest'])*.6-p['head'],L['neck']+L['head'])
    J['le']=off(J['ls'],p['la'],L['ua']); J['lw']=off(J['le'],p['lf'],L['fa'])
    J['re']=off(J['rs'],p['ra'],L['ua']); J['rw']=off(J['re'],p['rf'],L['fa'])
    J['lk'],J['la']=ik(J['lh'],(p['lx'],p['ly']-.28),L['th'],L['sh'],p['lk'])
    J['rk'],J['ra']=ik(J['rh'],(p['rx'],p['ry']-.28),L['th'],L['sh'],p['rk'])
    J['ha']=(p['lean']+p['chest'])*.6+p['head']; return J
LOOK=dict(top='yellow',sleeve=None,pants='cobalt',shoe='white',sole='brick',skin='skin1',hair='ink',hs='mop',shade='ink',inner='cream',open=1,brow=0,mouth='smile',eyes='dot',cuff=None,skirt=0)
def look(**k): d=dict(LOOK); d.update(k); return d
def shoe(cv,a,t,lk,side):
    cv.save(); cv.translate(*a); cv.rotate(0); s=t/45.0
    toe=.30+.42*abs(s); d=1 if s>=0 else -1; cv.scale(d,1)
    p=skia.Path(); p.moveTo(-.26,-.12); p.lineTo(.18,-.14); p.cubicTo(.3,-.02,toe+.05,.0,toe+.10,.16); p.lineTo(toe+.10,.20); p.lineTo(-.30,.20); p.close()
    cv.drawPath(p,fill(lk['shoe'])); cv.drawRoundRect(skia.Rect.MakeLTRB(-.32,.16,toe+.13,.29),.06,.06,fill(lk['sole'])); cv.restore()
def limb(cv,pts,w,c,corner=.5): cv.drawPath(poly(pts,False),line(c,w,corner=corner))
def headdraw(cv,J,p,lk):
    cv.save(); cv.translate(*J['hd']); cv.rotate(J['ha']); r=L['head']; t=p['turn']/45.0; hs=lk['hs']; H=fill(lk['hair'])
    if hs=='long': cv.drawPath(smooth([(-.66,-.35),(-.3,-.72),(.3,-.72),(.66,-.35),(.72,.5),(.62,.95),(-.62,.95),(-.72,.5)]),H)
    if hs=='bob': cv.drawPath(smooth([(-.70,-.3),(-.35,-.74),(.35,-.74),(.70,-.3),(.74,.42),(.45,.52),(-.45,.52),(-.74,.42)]),H)
    if hs=='perm':
        for i in range(11):
            a=math.pi*(-.12+1.24*i/10); cv.drawCircle(-.60*math.cos(a),-.12-.55*math.sin(a),.26,H)
    if hs=='bun': cv.drawCircle(.1*t,-.86,.27,H)
    # neck handled by body; ears
    for s in(-1,1): cv.drawCircle(s*.54-.10*t,.08,.12,fill(mix(lk['skin'],'brickd',.12)))
    f=smooth([(-.53,-.28),(0,-.62),(.53,-.28),(.52,.22),(.27,.57),(0,.64),(-.27,.57),(-.52,.22)]); cv.drawPath(f,fill(lk['skin']))
    # cheek shade
    cv.save(); cv.clipPath(f,True); cv.drawCircle(-.36+.22*t,.27,.12,fill('brick',.28)); cv.drawCircle(.36+.22*t,.27,.12,fill('brick',.28)); cv.restore()
    if lk.get('back'):
        cv.drawPath(smooth([(-.58,-.28),(-.3,-.70),(.3,-.70),(.58,-.28),(.56,.30),(.3,.52),(-.3,.52),(-.56,.30)]),H if hs!='bald' else fill(lk['skin'])); cv.restore(); return
    fx=.22*t; E=fill('ink'); 
    if lk['eyes']=='dot':
        for s in(-1,1): cv.drawOval(skia.Rect.MakeXYWH(s*.21+fx-.052,-.04,.104,.15),E)
    elif lk['eyes']=='happy':
        for s in(-1,1): cv.drawArc(skia.Rect.MakeXYWH(s*.22+fx-.11,-.02,.22,.2),200,140,False,line('ink',.07))
    elif lk['eyes']=='flat':
        for s in(-1,1): cv.drawLine(s*.21+fx-.10,.03,s*.21+fx+.10,.03,line('ink',.07))
    elif lk['eyes']=='wide':
        for s in(-1,1): cv.drawCircle(s*.21+fx,.03,.135,fill('white')); cv.drawCircle(s*.21+fx+lk.get('look',0)*.05,.03,.065,E)
    elif lk['eyes']=='down':
        for s in(-1,1): cv.drawArc(skia.Rect.MakeXYWH(s*.21+fx-.10,-.06,.2,.16),10,160,False,line('ink',.06))
    elif lk['eyes']=='side':
        for s in(-1,1): cv.drawOval(skia.Rect.MakeXYWH(s*.21+fx-.11,-.05,.22,.17),fill('white')); cv.drawCircle(s*.21+fx+.06*lk.get('look',1),.035,.055,E)
    elif lk['eyes']=='shade':
        cv.drawRoundRect(skia.Rect.MakeXYWH(fx-.46,-.10,.40,.24),.07,.07,E); cv.drawRoundRect(skia.Rect.MakeXYWH(fx+.06,-.10,.40,.24),.07,.07,E); cv.drawLine(fx-.5,-.05,fx+.5,-.05,line('ink',.05))
    if lk['eyes']!='shade':
        for s in(-1,1): cv.drawLine(s*.13+fx,-.20-.03*lk['brow'],s*.31+fx,-.20+.05*lk['brow'],line(lk['hair'],.065))
    if lk['mouth']=='smile': cv.drawArc(skia.Rect.MakeXYWH(fx-.14,.16,.28,.22),20,140,False,line('ink',.06))
    elif lk['mouth']=='open':
        m=skia.Path(); m.moveTo(fx-.17,.26); m.quadTo(fx,.30,fx+.17,.26); m.quadTo(fx+.12,.50,fx,.50); m.quadTo(fx-.12,.50,fx-.17,.26); cv.drawPath(m,fill('dark')); cv.save(); cv.clipPath(m,True); cv.drawCircle(fx,.52,.10,fill('brick')); cv.restore()
    elif lk['mouth']=='flat': cv.drawLine(fx-.10,.33,fx+.10,.33,line('ink',.06))
    elif lk['mouth']=='wob':
        q=skia.Path(); q.moveTo(fx-.16,.33); q.cubicTo(fx-.08,.25,fx-.02,.41,fx+.04,.32); q.cubicTo(fx+.08,.27,fx+.12,.38,fx+.16,.31); cv.drawPath(q,line('ink',.06))
    elif lk['mouth']=='o': cv.drawCircle(fx,.34,.07,fill('dark'))
    # hair front
    if hs=='mop': cv.drawPath(smooth([(-.60,.02),(-.66,-.38),(-.42,-.76),(.02,-.86),(.46,-.74),(.67,-.36),(.60,.02),(.47,-.20),(.22+.1*t,-.36),(-.04+.1*t,-.24),(-.26+.1*t,-.40),(-.46,-.18)]),H)
    elif hs=='crop': cv.drawPath(smooth([(-.56,-.08),(-.58,-.42),(-.3,-.72),(.3,-.72),(.58,-.42),(.56,-.08),(.42,-.36),(-.42,-.36)]),H)
    elif hs in('long','bob','bun'): cv.drawPath(smooth([(-.56,.0),(-.60,-.4),(-.3,-.74),(.3,-.74),(.60,-.4),(.56,.0),(.42,-.22),(.12,-.44),(-.42,-.18)]),H)
    elif hs=='perm':
        for x,y in((-.42,-.45),(-.15,-.54),(.15,-.54),(.42,-.45)): cv.drawCircle(x,y,.2,H)
    elif hs=='cap':
        cv.drawPath(smooth([(-.58,-.22),(-.50,-.62),(0,-.80),(.50,-.62),(.58,-.22),(0,-.30)]),H); cv.drawRoundRect(skia.Rect.MakeXYWH(-.42+.4*t,-.36,.84,.15),.07,.07,fill(mix(lk['hair'],'ink',.35)))
    elif hs=='helmet':
        cv.drawPath(smooth([(-.70,.05),(-.68,-.45),(-.35,-.86),(.35,-.86),(.68,-.45),(.70,.05),(.45,-.26),(-.45,-.26)]),H); cv.drawRect(skia.Rect.MakeXYWH(-.1,-.88,.2,.6),fill('cream'))
    elif hs=='bald':
        cv.drawArc(skia.Rect.MakeXYWH(-.2,-.72,.3,.3),200,110,False,line(lk['hair'],.06))
    cv.restore()
def figure(cv,p,lk=LOOK,sc=1.0,x=0,y=0):
    J=solve(p); cv.save(); cv.translate(x,y); cv.scale(sc,sc)
    if p.get('spin'):
        co=math.cos(R(p['spin'])); cv.translate(p['x'],0); cv.scale(max(.72,abs(co)),1); cv.translate(-p['x'],0)
        if co<0: lk=dict(lk,back=True,open=0)
    sl=lk['sleeve'] or lk['top']; sk=lk['skin']
    # legs
    pan=lk['pants']
    for a,b,c,t,s in((J['lh'],J['lk'],J['la'],p['lt'],-1),(J['rh'],J['rk'],J['ra'],p['rt'],1)):
        shoe(cv,c,t,lk,s)
        limb(cv,[b,c],.20,sk,0)
        d=(c[0]-b[0],c[1]-b[1]); e=(b[0]+d[0]*.86,b[1]+d[1]*.86)
        n=math.hypot(*d) or 1; u=(d[0]/n,d[1]/n); v=(-u[1],u[0]); q=(b[0]+d[0]*.34,b[1]+d[1]*.34); z=(b[0]+d[0]*.90,b[1]+d[1]*.90); pc=pan if s>0 else mix(pan,'ink',.14)
        cv.drawPath(poly([a,b,q],False),line(pc,.60,cap=skia.Paint.kButt_Cap,corner=.45)); cv.drawCircle(*a,.30,fill(pc))
        fl=lk.get('flare',.42); cv.drawPath(poly([(q[0]+v[0]*.30-u[0]*.02,q[1]+v[1]*.30-u[1]*.02),(q[0]-v[0]*.30-u[0]*.02,q[1]-v[1]*.30-u[1]*.02),(z[0]-v[0]*fl,z[1]-v[1]*fl),(z[0]+v[0]*fl,z[1]+v[1]*fl)]),fill(pc))
    cv.drawPath(poly([J['lh'],J['rh'],(J['pel'][0],J['pel'][1]+.35)]),line(pan,.5))
    # neck
    limb(cv,[J['neck'],J['hd']],.30,mix(sk,'brickd',.18),0)
    # torso
    ls,rs,lh,rh,m=J['ls'],J['rs'],J['lh'],J['rh'],J['mid']; n=J['neck']
    up=(J['pel'][0]-m[0],J['pel'][1]-m[1]); hem=.16
    T=smooth([(n[0]*.5+ls[0]*.5,ls[1]*.5+n[1]*.5-.06),(ls[0]-.10,ls[1]+.02),(m[0]-.60*lk.get('w',1),m[1]+.05),(lh[0]-.22,lh[1]+hem),(rh[0]+.22,rh[1]+hem),(m[0]+.60*lk.get('w',1),m[1]+.05),(rs[0]+.10,rs[1]+.02),(n[0]*.5+rs[0]*.5,rs[1]*.5+n[1]*.5-.06)],True,.62)
    cv.drawPath(T,fill(lk['top'])); cv.save(); cv.clipPath(T,True)
    if lk['open']: # inner shirt strip
        cv.drawPath(poly([(n[0]-.22,n[1]-.2),(n[0]+.22,n[1]-.2),(m[0]+.13,m[1]),(J['pel'][0]+.2,J['pel'][1]+.5),(J['pel'][0]-.2,J['pel'][1]+.5),(m[0]-.13,m[1])]),fill(lk['inner']))
    if lk.get('stripe'):
        for i in range(6):
            y0=n[1]+.35+i*.30; cv.drawLine(m[0]-1.4,y0,m[0]+1.4,y0+math.tan(R(p['lean']))*0,line(lk['stripe'],.11))
    cv.drawPath(poly([(ls[0]-.6,ls[1]-.4),(ls[0]+.10,ls[1]-.4),(m[0]-.38,m[1]),(lh[0]+.0,lh[1]+.6),(lh[0]-1,lh[1]+.6)]),fill('ink',.13)); cv.restore()
    if lk['skirt']:
        cv.drawPath(smooth([(lh[0]-.2,lh[1]-.2),(rh[0]+.2,rh[1]-.2),(rh[0]+.75,rh[1]+1.0),(J['pel'][0],J['pel'][1]+1.12),(lh[0]-.75,lh[1]+1.0)],True,.7),fill(lk['pants']))
    headdraw(cv,J,p,lk)
    for s,e,w,sh in((ls,J['le'],J['lw'],.12),(rs,J['re'],J['rw'],0)):
        d=(w[0]-e[0],w[1]-e[1]); q=(e[0]+d[0]*.80,e[1]+d[1]*.80); limb(cv,[(e[0]+d[0]*.5,e[1]+d[1]*.5),w],.20,sk,0)
        limb(cv,[s,e,q],.42,mix(sl,'ink',sh),.40)
        if lk['cuff']: limb(cv,[(e[0]+d[0]*.80,e[1]+d[1]*.80),(e[0]+d[0]*.86,e[1]+d[1]*.86)],.46,lk['cuff'],0)
        cv.drawCircle(*w,.185,fill(sk)); n2=math.hypot(*d) or 1; u=(d[0]/n2,d[1]/n2)
        cv.drawLine(w[0]+u[0]*.05,w[1]+u[1]*.05,w[0]+u[0]*.26,w[1]+u[1]*.26,line(sk,.15)); v=(-u[1],u[0]); cv.drawLine(*w,w[0]+u[0]*.12+v[0]*.2,w[1]+u[1]*.12+v[1]*.2,line(sk,.11))
    cv.restore(); return J
def bone(cv,a,b,w,c='cream'):
    d=(b[0]-a[0],b[1]-a[1]); n=math.hypot(*d) or 1; u=(d[0]/n,d[1]/n); v=(-u[1],u[0]); P=fill(c)
    cv.drawLine(*a,*b,line(c,w))
    for q in(a,b):
        for s in(-1,1): cv.drawCircle(q[0]+v[0]*w*.72*s,q[1]+v[1]*w*.72*s,w*.78,P)
def skeleton(cv,p,sc=1.0,x=0,y=0,c='cream',bg='ink',skull=True):
    J=solve(p); cv.save(); cv.translate(x,y); cv.scale(sc,sc)
    pe,m,n=J['pel'],J['mid'],J['neck']
    for i in range(9): # vertebrae
        t=i/8; q=((1-t)**2*pe[0]+2*t*(1-t)*m[0]+t*t*n[0],(1-t)**2*pe[1]+2*t*(1-t)*m[1]+t*t*n[1]); cv.drawCircle(q[0],q[1],.095,fill(c))
    cv.save(); cv.translate(*n); cv.rotate(p['lean']+p['chest'])
    for i in range(5):
        y0=.12+i*.20; w=.50-.05*abs(i-1.6); 
        for s in(-1,1):
            q=skia.Path(); q.moveTo(0,y0); q.cubicTo(s*w*1.1,y0-.14,s*w*1.25,y0+.20,s*.13,y0+.22); cv.drawPath(q,line(c,.085))
    cv.restore(); bone(cv,J['ls'],J['rs'],.08,c)
    cv.save(); cv.translate(*pe); cv.rotate(p['hip']); 
    for s in(-1,1): cv.drawPath(smooth([(s*.04,-.02),(s*.30,-.26),(s*.46,-.14),(s*.36,.14),(s*.14,.26)]),fill(c)); cv.drawCircle(s*.25,.03,.075,fill(bg))
    cv.restore()
    for a,b,d in((J['lh'],J['lk'],J['la']),(J['rh'],J['rk'],J['ra'])):
        bone(cv,a,b,.13,c); bone(cv,b,d,.11,c); cv.drawLine(d[0],d[1]+.12,d[0]+(.42 if d is J['ra'] else -.42),d[1]+.22,line(c,.14))
    for s,e,w in((J['ls'],J['le'],J['lw']),(J['rs'],J['re'],J['rw'])):
        bone(cv,s,e,.11,c); bone(cv,e,w,.09,c); d=math.degrees(math.atan2(w[0]-e[0],w[1]-e[1]))
        for k in(-34,-12,10,32): q=off(w,d+k,.13); z=off(w,d+k*1.25,.38); cv.drawLine(*q,*z,line(c,.06))
    if not skull: cv.restore(); return J
    cv.save(); cv.translate(*J['hd']); cv.rotate(J['ha']); cv.drawPath(smooth([(-.52,-.2),(-.3,-.6),(.3,-.6),(.52,-.2),(.42,.18),(.28,.30),(-.28,.30),(-.42,.18)]),fill(c)); cv.drawRoundRect(skia.Rect.MakeXYWH(-.27,.26,.54,.30),.12,.12,fill(c))
    t=p['turn']/45*.16
    for s in(-1,1): cv.drawOval(skia.Rect.MakeXYWH(s*.21+t-.13,-.17,.26,.27),fill(bg))
    cv.drawPath(poly([(t,.10),(t-.055,.20),(t+.055,.20)]),fill(bg)); cv.drawLine(-.20+t,.36,.20+t,.36,line(bg,.045))
    for i in(-.12,-.04,.04,.12): cv.drawLine(i+t,.29,i+t,.43,line(bg,.035))
    cv.restore(); cv.restore(); return J
# ---------- pose library ----------
P=dict(
 stand=pose(),
 hipR=pose(x=.34,y=-2.90,hip=14,lean=-10,chest=18,head=-6,turn=10,la=-38,lf=62,ra=62,rf=165,lx=-.75,rx=.62,lk=-.9,rk=.55,ax=-6),
 point=pose(x=-.28,y=-2.92,hip=-14,lean=10,chest=-22,head=-10,turn=20,la=-52,lf=40,ra=138,rf=142,lx=-.62,rx=.95,lk=-.6,rk=.95,ax=-14,rt=38),
 up=pose(x=0,y=-2.98,hip=6,lean=2,chest=-8,head=6,la=-150,lf=-188,ra=150,rf=172,lx=-.72,rx=.72,lk=-.8,rk=.8),
 robot=pose(x=0,y=-2.86,hip=-4,lean=0,chest=6,head=8,turn=-16,la=-84,lf=-178,ra=84,rf=4,lx=-.72,rx=.72,lk=-1,rk=1),
 drop=pose(x=0,y=-2.0,hip=0,lean=0,chest=0,head=0,la=-46,lf=26,ra=46,rf=-26,lx=-1.18,rx=1.18,lk=-1,rk=1,lt=-40,rt=40),
 kick=pose(x=-.36,y=-2.98,hip=-10,lean=-12,chest=6,head=8,turn=18,la=-108,lf=-150,ra=70,rf=112,lx=-.42,rx=1.75,ry=-1.15,lk=-.5,rk=.35,rt=45,lt=-25),
 twist=pose(x=.12,y=-2.42,hip=8,lean=-6,chest=12,head=-8,turn=-20,la=-70,lf=30,ra=78,rf=-20,lx=-.42,rx=.52,lk=1,rk=1,lt=38,rt=38),
 wave=pose(x=.22,y=-2.94,hip=8,lean=-6,chest=-14,head=10,turn=16,la=-96,lf=-62,ra=84,rf=128,lx=-.7,rx=.7,lk=-.7,rk=.7),
 slide=pose(x=-.5,y=-2.62,hip=-6,lean=16,chest=6,head=-8,turn=24,la=-72,lf=-10,ra=62,rf=70,lx=-1.35,rx=.55,lk=.6,rk=1,lt=-42,rt=30),
 chill=pose(x=-.1,y=-3.02,lean=2,chest=4,head=10,turn=14,la=-22,lf=30,ra=24,rf=-34,lx=-.4,rx=.5),
 shrug=pose(x=.1,y=-2.86,hip=5,lean=-3,chest=5,head=16,la=-34,lf=-122,ra=34,rf=122,lx=-.62,rx=.62,lk=-.8,rk=.8,sh=.16),
 pump=pose(x=.15,y=-2.8,hip=6,lean=-8,chest=6,head=-6,turn=12,la=-50,lf=-150,ra=140,rf=196,lx=-.8,rx=.7,lk=-.9,rk=.8),
 runA=pose(x=0,y=-2.88,hip=6,lean=4,chest=-6,head=4,turn=14,la=-60,lf=-170,ra=40,rf=-60,lx=-.40,ly=-1.25,rx=.45,lk=-1,rk=.4,lt=-10),
 clap=pose(x=0,y=-2.95,hip=0,chest=0,head=0,la=-158,lf=-206,ra=158,rf=206,lx=-.6,rx=.6,lk=-.7,rk=.7),
 fan=pose(x=.3,y=-2.8,hip=10,lean=-4,chest=14,head=8,turn=20,la=62,lf=118,ra=112,rf=140,lx=-.8,rx=.6,lk=-.8,rk=.7),
 tai=pose(x=-.3,y=-2.45,hip=-4,lean=4,chest=2,head=0,turn=-16,la=-86,lf=-100,ra=-10,rf=-88,lx=-1.1,rx=.9,lk=-1,rk=1),
 scoot=pose(x=.05,y=-2.35,hip=0,lean=-6,chest=-10,head=6,turn=22,la=20,lf=95,ra=62,rf=100,lx=-.5,rx=.6,lk=1,rk=1,lt=30,rt=34),
 air=pose(x=-.2,y=-2.6,hip=-10,lean=12,chest=-8,head=-14,turn=-14,la=-78,lf=-126,ra=36,rf=-72,lx=-1.0,rx=.8,lk=-.9,rk=.9),
 split=pose(x=0,y=-.62,hip=0,lean=0,chest=0,head=0,la=-128,lf=-160,ra=128,rf=160,lx=-2.72,rx=2.72,lk=-.2,rk=.2,lt=-45,rt=45),
 jump=pose(x=0,y=-3.7,hip=0,chest=0,head=0,la=-140,lf=-168,ra=140,rf=168,lx=-.85,ly=-1.35,rx=.85,ry=-1.35,lk=-1,rk=1,lt=-30,rt=30),
 step=pose(x=.30,y=-2.85,hip=8,lean=-7,chest=8,head=4,turn=24,la=-66,lf=-150,ra=70,rf=150,lx=-.35,rx=.85,lk=-.6,rk=.8,rt=40,lt=18),
 knock=pose(x=.1,y=-2.98,lean=-6,chest=0,head=4,turn=30,la=-20,lf=24,ra=70,rf=128,lx=-.45,rx=.5),
 phone=pose(x=0,y=-3.04,lean=0,chest=0,head=0,la=-16,lf=66,ra=16,rf=-66,lx=-.42,rx=.42,lt=-14,rt=14),
 still=pose(la=-10,lf=-4,ra=10,rf=4,lx=-.36,rx=.36,lt=-12,rt=12),
 sit=pose(x=0,y=-1.95,la=-20,lf=28,ra=20,rf=-28,lx=-.62,rx=.62,lk=-.8,rk=.8,lt=-12,rt=12),
 bow=pose(x=.0,y=-2.7,hip=0,lean=26,chest=30,head=20,la=-10,lf=10,ra=30,rf=60,lx=-.5,rx=.5),
)
P['spin']=dict(P['up'],spin=1); P['hopup']=dict(P['up'],hop=.8); P['shrug2']=dict(P['shrug'],x=-.1,head=-16,hip=-5,chest=-5)
