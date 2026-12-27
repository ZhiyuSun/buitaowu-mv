from core import *
from part1 import windows,eyes_b,nb,couch,BONES
# ============ 5 主歌二：沿走廊敲门 ============
DOORS=['brick','plum','cobalt','orange','green','brickd','plum','cobalt','brick','orange']; DW=560
JOIN=[1,2,3,4,5,6,7]  # who lives behind doors
IW=lambda i:2 if i==6 else i%6
def door(cv,i,b,opn,who):
    x=i*DW+300; c=DOORS[i%10]; rect(cv,x-14,300,308,560,mix('cream','ink',.25),1,6); rect(cv,x,314,280,546,WALLS[IW(i)][0] if opn>0 else 'dark')
    if opn>0: cv.save(); cv.clipRect(skia.Rect.MakeXYWH(x,314,280,546)); cv.drawPath(poly([(x+110,314),(x+170,314),(x+300,860),(x-20,860)]),fill('white',.35)); rect(cv,x,800,280,60,WALLS[IW(i)][1]); cv.restore()
    w=280*(1-.80*opn); rect(cv,x,314,w,546,c); k=w/280
    if opn<.9:
        rect(cv,x+34*k,350,212*k,200,mix(c,'ink',.2),1,4); rect(cv,x+34*k,590,212*k,220,mix(c,'ink',.2),1,4); cv.drawCircle(x+w-22*k,590,11*max(.3,k),fill('yellow'))
        cv.save(); cv.translate(x+140*k,450); cv.scale(k,1); cv.save(); cv.rotate(45); rect(cv,-46,-46,92,92,'brick' if c!='brick' else 'yellow',1,3); cv.restore(); cv.save(); cv.rotate(180); glyph(cv,'福',0,0,66,'yellow' if c!='brick' else 'brick'); cv.restore(); cv.restore()
    rect(cv,x+96,250,88,38,'cream',1,5); text(cv,str(1808+i),x+140,281,30,'brick','anton',.5); rect(cv,x+20,872,240,20,mix(c,'cream',.35),1,4)
def corridor(cv,b,camx,openf,dark=0,n=10):
    cv.save(); cv.translate(-camx,0); rect(cv,-1700,-100,n*DW+3800,1300,mix('pink','cream',.42)); rect(cv,-1700,560,n*DW+3800,320,'green'); rect(cv,-1700,552,n*DW+3800,12,'brick'); rect(cv,-1700,880,n*DW+3800,300,mix('orange','brickd',.35)); rect(cv,-1700,880,n*DW+3800,12,mix('orange','ink',.35))
    for k in range(-11,n*4+12): cv.drawLine(k*170+camx*.0,892,k*170-90,1090,line(mix('orange','ink',.25),4))
    for i in range(-3,n+1):
        x=i*DW; rect(cv,x+90,70,180,22,'white',1,8); cv.drawPath(poly([(x+90,92),(x+270,92),(x+420,880),(x-60,880)]),fill('white',.20))
        z=(i*7)%5; X=x+70
        if z==0: # bike
            for q in(0,120): cv.drawCircle(X-40+q+20,820,50,line('ink',9)); 
            cv.drawPath(poly([(X-20,820),(X+30,730),(X+90,730),(X+100,820),(X+30,820),(X+30,730)],False),line('brick',10)); cv.drawLine(X+90,730,X+76,690,line('ink',9)); cv.drawLine(X+12,722,X+48,722,line('ink',14))
        elif z==1: # shoe rack
            for q in range(3): rect(cv,X-30,740+q*48,170,10,'plum'); rect(cv,X-14+(q*31)%60,722+q*48,46,18,['yellow','pink','cobalt'][q],1,7); rect(cv,X+62,722+q*48,46,18,['mint','brick','orange'][q],1,7)
        elif z==2: # meters
            for q in range(4): rect(cv,X-24+(q%2)*76,360+(q//2)*92,64,78,mix('cream','ink',.18),1,6); cv.drawCircle(X+8+(q%2)*76,390+(q//2)*92,19,fill('white')); a=b*2+q; cv.drawLine(X+8+(q%2)*76,390+(q//2)*92,X+8+(q%2)*76+15*math.cos(a),390+(q//2)*92+15*math.sin(a),line('brick',4))
        elif z==3: # plant
            rect(cv,X,790,96,90,'brick',1,8)
            for a in(-36,-12,12,36): cv.save(); cv.translate(X+48,795); cv.rotate(a+4*tri(b)); cv.drawPath(smooth([(0,0),(-26,-80),(0,-170),(26,-80)]),fill(mix('green','ink',.25))); cv.restore()
        else: cat(cv,X+60,880,1.5,b)
    for i in range(-2,n): 
        o,w=openf(i); door(cv,i,b,o,w)
    cv.restore()
def fig(cv,p,lk,s,x,y,sh=True):
    if sh: cv.save(); cv.translate(x+p['x']*s,y+.04*s); cv.scale(1,.17); cv.drawCircle(0,0,1.45*s,fill('ink',.25)); cv.restore()
    figure(cv,p,lk,s,x,y)
def s_v2(cv,b): # 180..204
    rb=b
    v=DW/3.5; ks=lambda i:180.9+i*3.5+.35; camx=70+(min(b,202)-180)*v-1100 # knock beat for door i
    door_x=lambda i:i*DW+440
    def lead(q):
        q=min(q,202.0)
        if q<ks(0)-1: return door_x(0)-170-(ks(0)-1-q)*150
        i=max(0,int(math.floor((q-ks(0))/3.5))); u=q-ks(i); return door_x(i)-170+(DW*eio(u/1.6) if u>0 else 0)
    def opn(i):
        t=ks(i); return (back((b-t)/.35,1)*(1-eio((b-t-2.6)/.4)) if 0<=i<7 else (1-eio((b-181.2)/.5) if i==-1 else 0)),None
    corridor(cv,b,camx,opn); b=min(b,202.0); cv.save(); cv.translate(-camx,0); s=94; fl=905
    order=[i for i in range(7) if b>ks(i)+.45]
    for i in reversed(order):
        w=JOIN[i]; t=ks(i)+.65; u=eo((b-t)/1.6); slot=len([j for j in order if j>i]); 
        sl=sum(eio((b-ks(j)-.2)/1.2) for j in order if j>i)+1; tx=lead(b-.22*sl)-232*sl; x=door_x(i)+(tx-door_x(i))*eio((b-t)/1.8); y=fl-70+70*eo((b-t)/.5); 
        p=blend(P['up'] if b-t<.8 else P['hipR'],walk(b+i),eo((b-t-.5)/.8)); p['spin']=360*eio((b-t)/1.0) if b-t<1 else 0; fig(cv,p,CAST[w],s,x,y)
    kn=None
    for i in range(7):
        if ks(i)-1.0<b<ks(i)+.15: kn=i
    p=walk(b); 
    if kn is not None: e=eo((b-ks(kn)+1.0)/.3)*(1-eo((b-ks(kn))/.15)); k=dict(P['knock']); k['rf']+=26*math.sin((b)*math.pi*4); p=blend(p,k,e)
    fig(cv,p,CAST[0],s*1.04,lead(b),fl+22)
    if rb>202.5: e=back((rb-202.6)/.35); fig(cv,dict(P['still'],head=-8),dict(CAST[7],eyes='wide',mouth='o',look=-1),s*.92,door_x(6)+20,fl-62+(1-e)*0) if e>.02 else None
    if kn is not None and b<ks(kn) and rb<=202.02:
        for q in range(3): u=(b*2)%1; cv.drawArc(skia.Rect.MakeXYWH(lead(b)+150-20*q-20*u,470-22*q-20*u,60+44*q+40*u,60+44*q+40*u),-60,110,False,line('brick',8*(1-u)+2))
    cv.restore(); fus(cv,cur(b,20,22),rb,130)
def s_v2b(cv,b): # 204..212 grandma steps forward
    dk=eo((b-204)/.5); cv.save(); z=1+.10*eo((b-204)/2); cam(cv,z,960,560); corridor(cv,b,4100,lambda i:(0,None)); rect(cv,-300,-300,W+600,H+600,'dark',.80*dk); cv.drawPaint(skia.Paint(Color=0))
    fz=b>209.1; row=[3,4,2,0,5,6,7]; xs=[110,370,620,820,1150,1400,1660]
    xs=[80,330,560,1360,1590,1790]; row=[3,4,2,0,5,6]
    for k,(w,x) in enumerate(zip(row,xs)):
        lk=CAST[w]; p=twitch(b,.8,0) if not fz else dict(P['still']); L_=dict(lk,eyes='shade' if lk['eyes']=='shade' else('wide' if fz else 'side'),look=1 if x<960 else -1,mouth='o' if fz else 'smile'); fig(cv,p,L_,82,x,850)
    rect(cv,-300,-300,W+600,H+600,'dark',.55*dk)
    cv.drawPath(poly([(900,-120),(1020,-120),(1330,960),(590,960)]),fill('yellow',.30*dk)); cv.save(); cv.translate(960,955); cv.scale(1,.2); cv.drawCircle(0,0,372,fill('yellow',.55*dk)); cv.restore()
    GS=S('fan','-fan','runA','-runA','spin','split','split','split'); u=b-204; q=dance(b-204+.0,GS) if u<5.2 else dict(P['split']); 
    if u<.6: q=blend(walk(204),q,u/.6)
    if fz: q=dict(P['split'],la=-150,ra=150,lf=-150,rf=150,head=3*tri(b*2)*(b>210)); 
    lk=dict(CAST[1],eyes='happy' if not (b>210.4) else 'shade',mouth='open'); hopy=0
    fig(cv,q,lk,118,960,925)
    if fz: 
        for k in range(8): a=k*45+b*30; r=300+20*tri(b*2+k); cv.save(); cv.translate(960+math.cos(R(a))*r*1.3,560+math.sin(R(a))*r*.9); cv.rotate(a); sz=20+8*tri(b*2+k); cv.drawPath(poly([(0,-sz*1.6),(sz*.35,-sz*.35),(sz*1.6,0),(sz*.35,sz*.35),(0,sz*1.6),(-sz*.35,sz*.35),(-sz*1.6,0),(-sz*.35,-sz*.35)]),fill('cream')); cv.restore()
    cv.restore(); fus(cv,cur(b,23,23),b,130,104,960,250)
# ============ 6 预副歌二 ============
def s_p2a(cv,b): # 212..228 scanner sweeps the line-up
    cv.clear(col(mix('sky','cream',.45))); rect(cv,0,860,W,220,mix('cobalt','ink',.45)); 
    for i in range(12): rect(cv,i*180-30+0,0,90,860,mix('sky','cream',.62))
    z=1; row=[3,4,1,0,2,5,6,7]; s=88; fl=925; xs=[150+i*231 for i in range(8)]; ps=[dance(b+(0 if b<220 else (i%2)*8),CH) for i in range(8)]
    for w,x,p in zip(row,xs,ps): fig(cv,p,dict(CAST[w],mouth='flat',eyes='shade' if CAST[w]['eyes']=='shade' else 'flat') if False else CAST[w],s,x,fl)
    q=(b-212)/4; cx=960+(1100*math.cos(math.pi*q+math.pi)) if b<224 else 960; wd=520 if b<224 else 520+1500*eo((b-224)/1.2); bg=0x081440
    if b<224: cx=clamp(cx,-400,2300)
    else: cx=-140+1100*eo((b-224)/1.2) if False else 960+(1100*math.cos(math.pi*3+math.pi))*(1-eo((b-224)/1.2))
    cv.save(); cv.clipRRect(rrect(cx-wd/2,24,wd,H-250,26),True); cv.drawPaint(fill(bg)); g=skia.GradientShader.MakeRadial((cx,480),760,[col('sky',.42),col('cobalt',.08)]); cv.drawPaint(skia.Paint(Shader=g)); 
    for k in range(24): cv.drawLine(0,k*48+((b*48)%48),W,k*48+((b*48)%48),line('sky',1.5,.18))
    for x,p,w in zip(xs,ps,row):
        if abs(x-cx)<wd/2+260:
            cv.saveLayer(None,skia.Paint(Alphaf=.26,ColorFilter=skia.ColorFilters.Blend(col('sky'),skia.BlendMode.kSrcIn))); figure(cv,p,CAST[w],s,x,fl); cv.restore(); skeleton(cv,p,s,x,fl,'cream' if w else 'yellow',bg)
    cv.restore(); cv.drawRRect(rrect(cx-wd/2,24,wd,H-250,26),line('mint',9)); text(cv,'X-RAY',cx-wd/2+30,82,38,'mint','anton'); 
    films(cv,cur(b,24,26),b,968,124)
def s_p2b(cv,b): # 228..238 hiccup relay
    cv.clear(col('yellow')); cv.drawPath(poly([(0,860),(W,860),(W,H),(0,H)]),fill('orange'))
    for k in range(24): cv.save(); cv.translate(960,860); cv.rotate(k*15+b*4); cv.drawPath(poly([(-20,0),(20,0),(170,-1500),(-170,-1500)]),fill('cream',.32)); cv.restore()
    rect(cv,0,860,W,H,'orange'); row=[3,4,1,0,2,5,6,7]; s=88; fl=905; xs=[150+i*231 for i in range(8)]; t0=229.0; st=1.0
    for i,(w,x) in enumerate(zip(row,xs)):
        u=b-(t0+i*st); lk=CAST[w]; j=(math.sin(math.pi*clamp(u/.7)) if 0<u<.7 else 0); 
        if i==7 and u>0: j*=1.5
        if b>237: u=b-237; j=1.15*math.sin(math.pi*clamp(u/.8))
        p=twitch(b,.9) if u<0 or u>1 else dict(P['still']); p['y']-=1.1*j; p['ly']-=1.0*j; p['ry']-=1.0*j; p['la']-=80*j; p['ra']+=80*j; p['lx']-=.3*j; p['rx']+=.3*j; p['sh']+=.2*j
        L_=dict(lk,eyes='shade' if lk['eyes']=='shade' else('wide' if -.1<u<.7 else('side' if u<0 else 'dot')),look=-1 if u<0 else 1,mouth='o' if -.1<u<.7 else('smile' if u>0 else 'flat')); fig(cv,p,L_,s,x,fl)
        if 0<u<1.5:
            q=back(u/.25,2.5)*(1-eio((u-1.1)/.4)); cv.save(); cv.translate(x+(60 if i<7 else 14),158-34*u-34*(i%2)); cv.rotate(-8+(i%3)*8); ks_=(.72+.035*i) if b<237 else .66; cv.scale(q*ks_,q*ks_); cv.drawPath(smooth([(-110,-66),(0,-92),(120,-62),(128,40),(20,80),(-50,72),(-120,120),(-108,40)],True,.7),fill(['brick','cobalt','plum','brick'][i%4])); glyph(cv,'嗝',0,-4,110,'cream'); cv.restore()
    films(cv,cur(b,27,27),b,985,112)
def xbuild(cv,x,yb,w,h,b,c='cream'):
    """the building's own skeleton"""
    n=9; y=lambda i:yb-h*i/n; sw=lambda i:18*math.sin(math.pi*b+i*.7)*(i/n)
    for i in range(n*2+1): j=i/2; cv.drawRRect(rrect(x-24+sw(j),y(j)-13,48,26,9),fill(c))
    for i in range(1,n+1):
        for sd in(-1,1):
            q=skia.Path(); X=x+sw(i); q.moveTo(X,y(i)+20); q.cubicTo(X+sd*w*.55,y(i)-34,X+sd*w*.62,y(i)+44,X+sd*w*.16,y(i)+58); cv.drawPath(q,line(c,13))
    for sd in(-1,1): bone(cv,(x+sd*30,yb),(x+sd*w*.34,yb+90),20,c)
    X=x+sw(n); cv.save(); cv.translate(X,yb-h-96); cv.rotate(8*tri(b)); cv.scale(150,150); cv.drawPath(smooth([(-.52,-.2),(-.3,-.6),(.3,-.6),(.52,-.2),(.42,.18),(.28,.30),(-.28,.30),(-.42,.18)]),fill(c)); cv.drawRoundRect(skia.Rect.MakeXYWH(-.27,.26,.54,.30),.12,.12,fill(c))
    for sd in(-1,1): cv.drawOval(skia.Rect.MakeXYWH(sd*.21-.13,-.17,.26,.27),fill(0x081440))
    cv.drawPath(poly([(0,.10),(-.055,.20),(.055,.20)]),fill(0x081440)); cv.drawLine(-.2,.36,.2,.36,line(0x081440,.045)); 
    for i in(-.12,-.04,.04,.12): cv.drawLine(i,.29,i,.43,line(0x081440,.035))
    cv.restore()
def s_p2c(cv,b): # 238..244 the building's bones want out
    cv.clear(col('cobalt')); fz=b>=240; tr=(b-240)/4 if fz else 0; sx=(4+16*tr)*math.sin(b*46)*tr
    for i in range(40): cv.drawCircle((i*397)%1920,(i*211)%520,2.5+(i%3),fill('cream',.7))
    for i,(x,w,h,c) in enumerate([(120,240,700,'plum'),(420,230,560,'green'),(1500,230,600,'plum'),(1800,240,740,'green')]): bend(nb(i,mix(c,'ink',.25)),cv,x,H+10,w,h,0,0); eyes_b(cv,x,H-h+110,1.05,b,1 if x<960 else -1,False); cv.drawCircle(x,H-h+172,11,fill('cream'))
    cv.save(); cam(cv,1+.22*ein(tr),960,560); cv.translate(sx,0); W0,H0=540,1000; x=960; yb=H+20; m=tower(4,9,'brick','brickd',11,True,(130,147),.95,lambda i:dict(P['still']))
    hj=math.sin(math.pi*clamp((b-238)/.7))*(b<238.7); bend(m,cv,x,yb-70*hj,W0,H0*(1+.05*hj),0,0)
    if b<239.2:
        q0=back((b-238)/.25,2.5)*(1-eio((b-238.95)/.25)); cv.save(); cv.translate(x+470,300); cv.rotate(-6); cv.scale(2.3*q0,2.3*q0); cv.drawPath(smooth([(-110,-66),(0,-92),(120,-62),(128,40),(20,80),(-50,72),(-120,120),(-108,40)],True,.7),fill('yellow')); glyph(cv,'嗝',0,-4,110,'ink'); cv.restore()
    u=back((b-238.95)/.55,1); wd=640; top=yb-H0-170+(1-u)*-1200; cv.save(); cv.clipRRect(rrect(x-wd/2,top,wd,1120,26),True); cv.drawPaint(fill(0x081440)); cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((x,560),620,[col('sky',.42),col('cobalt',.08)]))); 
    cv.saveLayer(None,skia.Paint(Alphaf=.34,ColorFilter=skia.ColorFilters.Matrix([.10,.10,.05,0,.05,.22,.25,.08,0,.10,.35,.45,.20,0,.25,0,0,0,1,0]))); bend(m,cv,x,yb,W0,H0,0,0); cv.restore(); cv.restore(); cv.drawRRect(rrect(x-wd/2,top,wd,1120,26),line('mint',9))
    if u>.7: xbuild(cv,x,yb-60,W0*.8,H0-310,b if not fz else 240)
    for k in range(int(9*tr)):  # cracks
        r=random.Random(k); px_,py=x+(r.random()-.5)*W0,140+r.random()*800; pts=[(px_,py)]
        for q in range(5): px_+=(r.random()-.5)*90; py+=30+r.random()*30; pts.append((px_,py))
        cv.drawPath(poly(pts,False),line('yellow',8))
    cv.restore(); films(cv,cur(b,28,28),b,985,108)
    if b>243.4: cv.drawPaint(fill('cream',eio((b-243.4)/.6)))
# ============ 7 副歌二：楼被拆开 ============
def rm(cv,x,y,w,h,k,b,wh,seq=CH,mir=False):
    p=dance(b,seq); p=F(p) if mir else p; room(cv,x,y,w,h,k%6,p,CAST[wh],lamp=12*tri(b),sc=h*.118)
def s_c2a(cv,b): # 244..260 floors slide like drawers
    cv.clear(col('cobalt')); u=b-244; z=.98+.14*eo(1-u/1.2)+.02*pul(b,5)
    for k in range(9): cv.drawLine(-200+k*300+((b*40)%300),-50,-500+k*300+((b*40)%300),1200,line(mix('cobalt','sky',.25),46))
    cv.save(); cam(cv,z,960,540,-7+4*math.sin(b*.2)); rw,rh=500,300; n=math.floor(b/2); f=b/2-n; e=back(clamp(f/.42),1.4)
    for r in range(-1,5):
        d=1 if r%2 else -1; sh=((n+e-122)*d*rw*.5); y=r*(rh+26)-60; rect(cv,-900,y+rh,3700,26,'brickd'); rect(cv,-900,y+rh,3700,6,'cream')
        c0=math.floor((-500-sh)/rw)
        for c in range(c0,c0+7):
            x=c*rw+sh; k=(c*5+r*3)%8; rect(cv,x,y-4,rw,rh+4,'cream'); rm(cv,x+7,y+3,rw-14,rh-4,(c*2+r)%6,b,k,CH,(c+r)%2==0)
    cv.restore()
    for i in range(26): # screws & bricks flying off
        t=(b-244-(i%8)*1.9)%15/3.2; r=random.Random(i); 
        if 0<t<1: x=r.random()*W+(r.random()-.5)*700*t; y=300*r.random()-420*t+1500*t*t; cv.save(); cv.translate(x,y); cv.rotate(b*200*(r.random()-.5)); rect(cv,-24,-13,48,26,['brick','yellow','cream'][i%3],1,4); cv.restore()
    tiles(cv,cur(b,29,30),b,960,985,116)
# --- group stage -----------------------------------------------------------
def stage(cv,b,seq=CH,bg='pink',light=True,spread=1.,offs=0):
    cv.clear(col(bg)); 
    for i in range(9): # stacked rooms as backdrop, equaliser heights
        h=210+440*eq(b,i+2)*.75; x=i*W/9; rect(cv,x+10,640-h,W/9-20,h+60,WALLS[(i*2+1)%6][0]); 
        for k in range(int(h//92)): rect(cv,x+34,640-h+22+k*92,64,56,'dark' if (i+k+int(b))%3 else 'cream',.85,4); rect(cv,x+116,640-h+22+k*92,64,56,'dark' if (i+k+int(b))%4 else 'yellow',.85,4)
    rect(cv,-500,650,W+1000,900,'plum'); vp=(960,330)
    for r in range(8): # light-up floor
        y0,y1=650+430*(r/6)**1.35,650+430*((r+1)/6)**1.35
        for c in range(-9,11):
            X=lambda c,y:960+(c-.5)*190*(y-vp[1])/(650-vp[1]) ; hot=((c*3+r*5+int(b)*7)%5==0) or ((c+r+int(b))%4==0); 
            cc=['yellow','pink','mint','sky','orange'][(c+r*2+int(b))%5] if hot else('plum' if (c+r)%2 else mix('plum','ink',.25)); cv.drawPath(poly([(X(c,y0),y0),(X(c+1,y0),y0),(X(c+1,y1),y1),(X(c,y1),y1)]),fill(cc,1 if not hot else .55+.45*pul(b,2.5)))
    if light:
        for k in range(5): a=20*math.sin(b*.5+k*1.3); cv.save(); cv.translate(200+k*380,-20); cv.rotate(a); cv.drawPath(poly([(-26,0),(26,0),(190,1100),(-190,1100)]),fill('white',.13)); cv.restore()
    s1,s2=76,98
    for w,x in((5,300),(4,740),(6,1180),(7,1620)): fig(cv,dance(b+offs,seq),CAST[w],s1,960+(x-960)*spread,790)
    for w,x in((3,250),(1,610),(2,1310),(3,-999),(0,960)):
        if x>0: fig(cv,dance(b,seq),CAST[w],s2*(1.14 if w==0 else 1),960+(x-960)*spread,960 if w else 985)
PZ=870; 
def puzzle_moves():
    r=random.Random(12); g=list(range(9)); hole=8; mv=[]; last=None
    for _ in range(13):
        R_,C_=divmod(hole,3); opt=[(R_+a)*3+C_+d for a,d in((1,0),(-1,0),(0,1),(0,-1)) if 0<=R_+a<3 and 0<=C_+d<3]; opt=[o for o in opt if o!=last]; o=r.choice(opt); g[hole],g[o]=g[o],g[hole]; last=hole; mv.append((hole,o)); hole=o
    return g,mv[::-1]
PG,PM=puzzle_moves(); _off=skia.Surface(PZ,PZ)
def s_c2b(cv,b): # 260..276 sliding puzzle: the stuck level gets solved
    G_=mix('mint','green',.30); cv.clear(col(G_)); 
    for i in range(-2,20): 
        for j in range(9): cv.drawCircle(i*130+(j%2)*65+((b*30)%130),j*130+20,9,fill(mix(G_,'green',.5)))
    fin=eo((b-274.2)/1.6); bx,by=90,105; T=PZ/3
    o=_off.getCanvas(); o.save(); o.translate(-(W-H)/2*PZ/H,0); o.scale(PZ/H,PZ/H); stage(o,b,CH,spread=.62); o.restore(); img=_off.makeImageSnapshot()
    cv.save(); 
    if fin>0: k=1+fin*1.25; cam(cv,k,bx+PZ/2+(960-bx-PZ/2)*(1-fin),by+PZ/2+(540-by-PZ/2)*(1-fin))
    rect(cv,bx-34,by-34,PZ+68,PZ+68,'cream',1,22); rect(cv,bx-10,by-10,PZ+20,PZ+20,'dark',1,8)
    g=list(PG); m=clamp((b-260.6)/1.0,0,13); n=int(m); f=back(clamp((m-n)/.45),1.2)
    for a,h in PM[:n]: g[a],g[h]=g[h],g[a]
    mov=PM[n] if n<13 else None; solved=b>273.6
    if b>274.0: cv.drawImageRect(img,skia.Rect.MakeXYWH(bx,by,PZ,PZ),skia.SamplingOptions(skia.FilterMode.kLinear))
    for pos in range(9 if b<=274.0 else 0):
        pc=g[pos]; 
        if pc==8 and not solved: continue
        r,c=divmod(pos,3); x,y=c*T,r*T
        if mov and pos==mov[0] and False: pass
        if mov:
            a,h=mov
            if g[a]!=8 and pos==a: r2,c2=divmod(h,3); x+=(c2*T-x)*f; y+=(r2*T-y)*f
            elif g[h]!=8 and pos==h: r2,c2=divmod(a,3); x+=(c2*T-x)*f; y+=(r2*T-y)*f
        sr,sc=divmod(pc,3); gp=5*(1-eo((b-273.6)/.5)) if solved else 5; 
        q=back((b-273.4)/.5) if pc==8 else 1; cv.save(); cv.translate(bx+x+T/2,by+y+T/2); cv.scale(q,q); cv.translate(-T/2,-T/2); cv.clipRRect(rrect(gp,gp,T-2*gp,T-2*gp,10*gp/5),True); cv.drawImageRect(img,skia.Rect.MakeXYWH(sc*T,sr*T,T,T),skia.Rect.MakeWH(T,T),skia.SamplingOptions(skia.FilterMode.kLinear)); cv.restore()
    cv.restore()
    if fin<=0 or True:
        cv.save(); cv.translate(0,-0); a=1-fin
        if a>0:
            cv.save(); cv.translate(900*fin,0); lv=min(13,n+1); rect(cv,1090,70,740,120,'dark',1,16); text(cv,'LEVEL 1807' if not solved else 'CLEAR !',1130,156,74,'mint' if not solved else 'yellow','anton'); text(cv,f'{lv:02d}/13',1790,156,60,'cream','anton',1); 
            for k in range(13): rect(cv,1094+k*57,214,46,22,'yellow' if k<=n and m>0 else 'green',1,5)
            i=cur(b,31,32)
            if i is not None:
                t=LY[i][1]; parts=t.split(' ') if ' ' in t else ([t[:4],t[4:]]); 
                for q,part in enumerate(parts): ptiles(cv,part,i,b,1460,400+q*190+ (90 if len(parts)<2 else 0),128,sum(len(x) for x in parts[:q]))
            for w,x in((0,1230),(1,1460),(2,1690)): fig(cv,dance(b,HOOK) if w!=1 else F(dance(b,HOOK)),CAST[w],56,x,1015)
            cv.restore()
        cv.restore()
def ptiles(cv,part,i,b,cx,y,s,j0):
    n=len(part); gap=14; w=n*s+(n-1)*gap; k=min(1,730/w)
    for j,ch in enumerate(part):
        q,o=anim(i,j+j0,b,n)
        if q<=0 or o>=1: continue
        a,f=TILE[(j+j0+i*2)%6]; bob=-9*pul(b)*((j+int(b))%2); cv.save(); cv.translate(cx+(-w/2+s/2+j*(s+gap))*k,y+bob); cv.scale(q*k*(1-o),q*k*(1-o)); cv.rotate(2.2*tri(b+j)); rect(cv,-s/2-2,-s/2+5,s+18,s+16,'ink',.3,8); rect(cv,-s/2-7,-s/2-7,s+14,s+14,'cream',1,9); rect(cv,-s/2,-s/2,s,s,a,1,5); glyph(cv,ch,0,0,s*.8,f); cv.restore()
def s_c2c(cv,b): # 276..292 everybody, one floor
    u=(b-276)/16; z=1.22-.22*eo((b-276)/1.5)+.10*eio((b-284)/8)+.02*pul(b,6); cv.save(); cam(cv,z,960+130*math.sin(u*math.pi*2)*.6,560+30*eio((b-284)/8),1.6*math.sin(b*.4)); stage(cv,b,HOOK+MOVE2 if b<284 else MOVE4+MOVE1,offs=0); cv.restore(); tiles(cv,cur(b,33,34),b,960,1000 if False else 95,108)
# --- one hair ---------------------------------------------------------------
def hairpts(p,ox,oy,s):
    J=solve(p); g=lambda q,dx=0,dy=0:(ox+(q[0]+dx)*s,oy+(q[1]+dy)*s); h=J['hd']; o=[g(J['la'],-.45,.24),g(J['la'],-.02,.16),g(J['lk'],-.10),g(J['lh'],-.12),g(J['mid'],-.34),g(J['ls']),g(J['le'],0,.05),g(J['lw']),g(J['lw'],-.10,-.22),g(J['le'],.06,-.16),g(J['ls'],.12,-.12),g(J['neck'],-.10,-.05)]
    o+=[g(h,-.50,.14),g(h,-.42,-.42),g(h,.10,-.62),g(h,.52,-.22),g(h,.40,.36),g(h,-.02,.52),g(h,.12,.60)]
    o+=[g(J['neck'],.16,.0),g(J['rs'],-.05,-.10),g(J['re'],-.02,-.14),g(J['rw'],.02,-.10),g(J['rw'],.16,.10),g(J['re'],.06,.14),g(J['rs'],-.02,.16),g(J['mid'],.34),g(J['rh'],.14),g(J['rk'],.10),g(J['ra'],.05,.16),g(J['ra'],.50,.24)]; return o
def s_hair(cv,b,quick=False): # 292..301
    cv.clear(col('brick')); u=b-292; e=1 if quick else eio((u-1.4)/1.3); HS=S('hipR','-hipR','point','-point','up','drop','kick','-kick'); n=3
    N=31*n+8*2; float_=[(960+260*math.sin(i*.11+b*1.2)*(1-.2*u)+ (i-N/2)*3.2,-420+u*620+i*3.4+60*math.sin(i*.19+b)) for i in range(N)]
    tgt=[]
    for k in range(n):
        p=dance(b+k*.0,HS) if k!=1 else F(dance(b,HS)); p['spin']=0; tgt+=hairpts(p,[430,960,1490][k],905,[88,102,88][k])
        if k<n-1: 
            a=[430,960,1490][k]+150; c=[430,960,1490][k+1]-150; tgt+=[(a+(c-a)*(j+1)/9,930+36*math.sin((j+1)*1.4+b*math.pi)*math.sin(math.pi*(j+1)/9)) for j in range(8)]
    head=[(-60,930+20*tri(b)),(120,915-14*tri(b))]; tail=[(1800,915+14*tri(b)),(1990,900)]
    pts=[(f[0]+(t[0]-f[0])*e,f[1]+(t[1]-f[1])*e) for f,t in zip(float_,tgt)]
    if e>=.999: pts=head+pts+tail
    P_=smooth(pts,False,.52); cv.save(); cv.translate(10,14); cv.drawPath(P_,line('brickd',8)); cv.restore(); cv.drawPath(P_,line('cream',8))
    if not quick: hairtext(cv,cur(b,35,35),b)
def hairtext(cv,i,b):
    if i is None: return
    L,w=layout(LY[i][1],104,16)
    for j,(ch,x) in enumerate(L):
        q,o=anim(i,j,b,len(L))
        if q>0 and o<1: cv.save(); cv.translate(960+x,112-6*pul(b)*((j+int(b))%2)); cv.scale(q*(1-o),q*(1-o)); glyph(cv,ch,0,0,104,'cream'); cv.restore()
# --- thermal ------------------------------------------------------------------
def lut():
    st=[(0,(6,4,40)),(55,(70,10,120)),(110,(200,30,110)),(160,(250,95,40)),(205,(255,190,40)),(255,(255,252,225))]; t=[[],[],[]]
    for v in range(256):
        for (a,c),(d,e) in zip(st,st[1:]):
            if a<=v<=d: q=(v-a)/(d-a); [t[k].append(int(c[k]+(e[k]-c[k])*q)) for k in range(3)]; break
    return t
_L=lut(); THERM=skia.ColorFilters.Compose(skia.TableColorFilter.MakeARGB(list(range(256)),*_L),skia.ColorFilters.Matrix([.3,.55,.15,0,0]*3+[0,0,0,1,0]))
def s_heat(cv,b,quick=False): # 301..308
    fz=305.95<b<307.0 and not quick; bb=306. if fz else b; heat=clamp((b-300)/7) if not quick else 1
    cv.saveLayer(None,skia.Paint(ColorFilter=THERM)); cv.clear(skia.Color(30,30,30)); 
    for k in range(9): cv.drawCircle(960,620,(9-k)*130,fill('white',.045))
    s=[104,128,104]
    for w,x,sz in((1,400,92),(0,960,112),(4,1520,92)):
        p=dance(bb+w*0,S('runA','-runA','jump','drop','runA','-runA','hopup','kick')); gl=skia.Paint(MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,34),Color=skia.Color(255,255,255,int(120+100*heat))); J=solve(p)
        for a,c in(('ls','lh'),('rs','rh'),('lh','lk'),('rh','rk')): gl.setStyle(skia.Paint.kStroke_Style); gl.setStrokeWidth(80); cv.drawLine(x+J[a][0]*sz,930+J[a][1]*sz,x+J[c][0]*sz,930+J[c][1]*sz,gl)
        c=lambda v:(v<<16)|(v<<8)|v; hot=int(150+70*heat); figure(cv,p,look(top=c(hot),pants=c(hot-45),hair=c(110),skin=c(min(255,hot+45)),shoe=c(90),sole=c(60),inner=c(min(255,hot+30)),hs=CAST[w]['hs'],mouth='open',eyes='happy',cuff=None),sz,x,930)
        for k in range(8): u=(b*.8+k/8)%1; cv.drawCircle(x+(k-3.5)*46+16*math.sin(b*3+k),930-6.2*sz-u*150,18*(1-u),fill('white',.5*(1-u)))
    cv.restore()
    if quick: return
    kc=int(1807*eo((b-300.6)/6.2)) if not fz else int(1807*eo(5.4/6.2)); rect(cv,1390,60,470,170,'ink',.85,16); t=f'{kc:04d}'
    text(cv,t,1420,190,124,'yellow','anton'); text(cv,'KCAL',1836,184,54,'cream','anton',1); rect(cv,70,70,26,560,'ink',1,6)
    for k in range(40): v=255-int(k*6.4); rect(cv,74,74+k*13.8,18,14.4,(_L[0][v]<<16)|(_L[1][v]<<8)|_L[2][v])
    text(cv,'41°C',108,96,34,'cream','anton'); text(cv,'18°C',108,630,34,'cream','anton'); tiles(cv,cur(b,36,36),b,960,985,118)
SC=[(180,204,s_v2),(204,212,s_v2b),(212,228,s_p2a),(228,238,s_p2b),(238,244,s_p2c),(244,260,s_c2a),(260,276,s_c2b),(276,292,s_c2c),(292,301,s_hair),(301,308,s_heat)]
