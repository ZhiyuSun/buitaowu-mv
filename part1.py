from core import *
# ============ 0 前奏：大楼 ============
def s_intro(cv,b): # -1.1 .. 20
    g=[px('现在不跳'),px('舞要干嘛')]; when=[8,8.5,9,9.5,10,11,12,12.5]
    n=int(2.6**clamp(math.floor(b)+1,0,7.9)) if b>=0 else 0; rr=random.Random(77); lit={(rr.randrange(32),rr.randrange(54)):rr.random() for _ in range(1100)}; order=list(lit)[:n]; seton=set(order)
    lvl=[0]*54
    def colf(r,c,rng):
        z=rng.random(); pal=['yellow','yellow','cream',mix('yellow','cream',.5),mix('yellow','orange',.25)]
        if b<8:
            if (r,c) in seton: return pal[int(z*5)] if (hash((r,c,int(b)))%5) else mix('yellow','orange',.6)
            return None
        for k,r0 in((0,3),(1,17)):
            rr_,cc=r-r0,c-3
            if 0<=rr_<12 and 0<=cc<48 and g[k][rr_,cc]:
                if b>=when[k*4+cc//12]: 
                    hot=(int(b*2)+c//3+r//3)%7==0 and b>13
                    return 'pink' if hot else pal[int(z*5)]
        if b>=12.9: # equaliser breathing under the title
            if r>=30 and False: return None
        return None
    z=1.10 if b<3 else 1.10-.10*eio((b-3)/5)
    z=z+.05*math.exp(-3*max(0,b-8))*(b>=8); cx,cy=960,540
    if b<3:
        e=eio((b+.6)/3.2); zz=math.exp(math.log(17)*(1-e)); q=(1-1/zz)/(1-1/17); z=zz*1.10; cx=960+(RED[0]-960)*q; cy=540+(RED[1]-540)*q
    if b>17: 
        e=clamp((b-17)/3); k=eio(e)**1.25; z=math.exp(math.log(30)*k); f=1-1/z if z>1 else 0; q=(1-1/z)/(1-1/30); cx=960+(RED[0]-960)*q; cy=540+(RED[1]-540)*q
    cv.save(); cam(cv,z,cx,cy); facade_px(cv,colf,b=b); 
    cr=[l.split(']',1)[1].strip() for l in open(LRC,encoding='utf-8').read().splitlines()[:3]]
    who='演唱 '+cr[0].split(' - ')[-1]; vsign(cv,1867,430,who.replace(' ','·'),b,2,'brick',56)
    vsign(cv,53,570,cr[1].replace('：','·').replace('/','・'),b,3,'plum',46); vsign(cv,1867,790,cr[2].replace('：','·'),b,4,'green',46); 
    cv.restore()
    if b>19.2: cv.drawPaint(fill('brick',eio((b-19.2)/.8)))
# ============ 1 主歌一：刷手机的人 ============
def windows(cv,b,z,cx,cy,item,deco=False):
    """8 live windows, item(k)->(pose,look,lit,lamp,phone)"""
    cv.save(); cam(cv,z,cx,cy); its=[item(k) for k in range(8)]
    f_windows(cv,[i[0] for i in its],[i[1] for i in its],[i[3] for i in its],8*tri(b*.5),[i[2] for i in its],deco)
    for k,i in enumerate(its):
        if i[4]:
            x=(k%4)*480+44; y=(k//4)*560+34; cv.save(); cv.clipRRect(rrect(x,y,392,430,8),True); s=430*.118; phoneglow(cv,solve(i[0]),s,x+196,y+430*.88+430*.045-s*.05,i[4]); cv.restore()
    cat(cv,1412,470,.9,b); cv.restore()
def bored(k,b):
    p=dict(P['phone']); p['head']=6*math.sin(b*.7+k*1.7); p['x']=.06*math.sin(b*.5+k); p['ra']+=3*tri(b*2+k)*0; return p
DULL=lambda k:dict(CAST[CASTK[k]],eyes='down' if CAST[CASTK[k]]['eyes']!='shade' else 'shade',mouth='flat')
def costume(k,n):
    r=random.Random(k*31+n*7); return look(top=r.choice([c for c in['brick','pink','cobalt','white','mint','orange','yellow','plum'] if c not in(WALLS[WALLK[k]][0],'mint' if k==1 else '')]),pants=r.choice(['plum','ink','cobalt','green','cream','brick']),hs=r.choice(['mop','perm','bun','crop','long','bob','cap','helmet']),hair=r.choice(['ink','brickd','cream','green','yellow','plum']),eyes=r.choice(['dot','happy','shade']),mouth=r.choice(['smile','open']),open=r.random()<.5,inner=r.choice(['yellow','cream','pink']),stripe=r.choice([None,None,'white','brick']),skin=CAST[CASTK[k]]['skin'],shoe=r.choice(['white','yellow','pink']))
def s_v1a(cv,b): # 20..28.5  hop styles
    if b<20.6: cv.clear(col('brick'))
    cx=700+ (b-20)*62; z=1.55
    def it(k):
        n=int(b-20+.02); 
        if n<4 or k==0: return bored(k,b),DULL(k),.62,0,1.
        q=S('hipR','robot','wave','shrug','point','pump')[(n*5+k*3)%6]; u=(b-20+.02)%1; p=blend(bored(k,b),q,back(clamp(u/.35))*(1-eio((u-.7)/.3))); return p,costume(k,n),1,6*tri(b),0
    windows(cv,b,z,cx,300,it); rect(cv,0,790,W,290,'brickd'); rect(cv,0,790,W,14,'cream',.9); washing(cv,cur(b,3,3),b,868,1.75)
def s_v1b(cv,b): # 28.5..36.5  follow the trend
    T1=dict(eyes='shade',mouth='smile'); 
    def it(k):
        base=CAST[CASTK[k]]
        if k==0: return bored(0,b),DULL(0),.55,0,1.
        j=[9,0,1,2,3,4,5,6][k]; a=(b-29-j*.45)/.4; c=(b-33-j*.35)/.4
        if a<0: return bored(k,b),DULL(k),.55,0,1.
        if c<0: return blend(bored(k,b),S('robot')[0],back(a)),dict(base,eyes='shade',mouth='smile') if a>.4 else DULL(k),1,0,0
        pq=S('robot','fan'); q=blend(pq[0],dance(b,S('fan','-fan')),back(c)); return q,dict(base,eyes='shade',mouth='smile',hs='cap',hair='yellow') if c>.4 else dict(base,eyes='shade',mouth='smile'),1,8*tri(b)*(c>0),0
    z=1.06-.02*eo((b-28.5)/2); windows(cv,b,z,960,505,it); washing(cv,cur(b,4,4),b,486,1.5)
PATH=[1,2,3,7,6,5,4,0]
def winc(k): return (k%4)*480+240,(k//4)*560+34+150
def s_v1c(cv,b): # 36.5..44.5 copy-paste smile
    st=36.55; step=.92; i=(b-st)/step
    def it(k):
        n=PATH.index(k); 
        if k==0: return bored(0,b),dict(DULL(0),eyes='side',look=1),.55,0,1.
        u=clamp((i-n)/.25+.0); 
        if u<=0: return bored(k,b),DULL(k),.55,0,1.
        p=blend(bored(k,b),dict(P['phone'],head=8*tri(b),y=-3.0),back(u)); return p,dict(CAST[CASTK[k]],eyes='happy' if CAST[CASTK[k]]['eyes']!='shade' else 'shade',mouth='open'),1,0,.8
    cv.save(); windows(cv,b,1.04,960,512,it); cam(cv,1.04,960,512)
    if i>-1:
        n=int(math.floor(i)); u=i-n; a=winc(PATH[clamp(n,0,7).__int__()]); 
        if n<0: a=(-80,60); c=winc(1); 
        else: c=winc(PATH[min(7,n+1)])
        e=eio(u*1.25); x=a[0]+(c[0]-a[0])*e; y=a[1]+(c[1]-a[1])*e-150*math.sin(math.pi*e)
        if n<7: bubble(cv,x,y,1.5+.35*math.sin(math.pi*e),'smile',rot=20*tri(b*2))
    cv.restore(); washing(cv,cur(b,5,5),b,486,1.45)
def s_v1d(cv,b): # 44.5..52 it doesn't work on him
    z=2.16+.05*(b-44)/8; hit=45.0; lk=dict(CAST[0])
    if b<hit: lk.update(eyes='side',look=-1,mouth='flat')
    elif b<46.2: lk.update(eyes='wide',mouth='o')
    elif b<49: lk.update(eyes='happy' if int(b*4)%5 else 'dot',mouth='wob' if int(b*4)%3 else 'smile')
    else: lk.update(eyes='flat' if 50<b<50.25 or 51<b<51.2 else 'dot',mouth='flat')
    def it(k):
        if k==0:
            p=bored(0,b); p['turn']=0; p['head']=0
            if b<49: p['y']+=.12*math.exp(-6*abs(b-hit))*(b>hit); p['head']=9*math.sin(b*17)*math.exp(-2*max(0,b-hit))*(b>hit)+ (3*math.sin(b*23) if 46.2<b<49 else 0)
            return p,lk,(.8 if b<49 else .5),0,(1. if b<49 else 0)
        return dict(P['phone']),dict(CAST[CASTK[k]],eyes='happy',mouth='open'),.8,0,.8
    windows(cv,b,z,240,258,it)
    if b<49: # bubble presses on his face, then falls off
        if b<hit: e=eo((b-43.9)/(hit-43.9)); x=2100+(990-2100)*e; y=170+110*e; r=0
        else: e=0; x=990+190*eo((b-hit)/1.2)+6*math.sin(b*23); y=280-170*math.sin(math.pi*clamp((b-hit)/1.6))*.6+40*clamp((b-hit)/1.6); r=20*math.sin(b*9)
        bubble(cv,x,y,3.2,'smile',rot=r)
    elif b<51: u=b-49; bubble(cv,1186+10*u,318+900*u*u*.6,3.2,'flat',mix('yellow','cream',.4),60*u)
    if b<49.6: tiles(cv,cur(b,6,6),b,960,960,118)
# ============ 2 预副歌一：骨头先动 ============
def panel(cv,x,q,fn,bg):
    if q<=0: return
    cv.save(); cv.translate(0,(1-q)*1100*(1 if x!=670 else -1)); rect(cv,x-12,38,604,764,'cream',1,18); cv.clipRRect(rrect(x,50,580,740,10),True); rect(cv,x,50,580,740,bg); cv.translate(x,50); fn(); cv.restore()
def s_p1a(cv,b): # 52..60
    cv.clear(col('dark')); 
    for i in range(14): cv.drawCircle(960,420,(i+(b%1))*110,line('plum',18,.35))
    def foot():
        rect(cv,0,610,580,130,mix('mint','green',.8)); a=-24*max(0,math.sin(math.pi*2*(b+.25)))**1.0; 
        cv.save(); cv.translate(150,600); cv.drawPath(smooth([(-60,-760),(150,-760),(205,-120),(-95,-110)],True,.2),fill('cream')); cv.drawRect(skia.Rect.MakeXYWH(5,-130,85,110),fill('skin1')); cv.rotate(a)
        cv.drawPath(smooth([(-70,-60),(20,-92),(140,-78),(300,-22),(330,18),(-80,18)],True,.6),fill('white')); rect(cv,-92,2,436,38,'yellow',1,16); cv.drawPath(smooth([(110,-86),(190,-120),(250,-40),(200,-30)],True,.6),fill('brick')); cv.restore()
        for k in range(3): 
            u=(b%1); cv.drawArc(skia.Rect.MakeXYWH(420-40*k-60*u,520-50*k-40*u,120+80*k+120*u,120+80*k+80*u),-70,70,False,line('ink',9*(1-u)))
    def glass():
        rect(cv,0,560,580,180,mix('orange','brickd',.5)); j=16*pul(b,6); cv.save(); cv.translate(290,560-j); cv.rotate(3*math.sin(b*13)*pul(b,3)); cv.drawPath(poly([(-120,-330),(120,-330),(92,0),(-92,0)]),fill('white',.35)); lv=-220
        pts=[(-112,lv+16*math.sin(b*12.56)*pul(b,2.5))]+[(-112+224*i/12,lv+18*pul(b,2.5)*math.cos(i*1.1+b*25)) for i in range(1,12)]+[(112,lv-16*math.sin(b*12.56)*pul(b,2.5)),(90,-10),(-90,-10)]; cv.drawPath(poly(pts),fill('cobalt',.85)); cv.drawPath(poly([(-120,-330),(120,-330),(92,0),(-92,0)]),line('cream',9)); cv.restore()
        for k in range(4): u=(b%1); cv.drawCircle(290+(k-1.5)*70,300-110*u-j-20*(k%2),11*(1-u),fill('cobalt'))
    def heart():
        s=9.5*(1+.16*pul(b,5)+.09*pul(b+.72,6)); cv.save(); cv.translate(290,380); 
        for k in range(3): cv.save(); q=1+.45*k+.45*(b%1); cv.scale(s*q,s*q); cv.drawPath(smooth([(0,18),(-18,0),(-12,-15),(0,-6),(12,-15),(18,0)]),line('cream',.9,.5*(1-(k+b%1)/3))); cv.restore()
        cv.scale(s,s); cv.drawPath(smooth([(0,18),(-18,0),(-12,-15),(0,-6),(12,-15),(18,0)]),fill('brick')); cv.drawCircle(-8,-7,3,fill('pink')); 
        for sd in(-1,1): cv.drawLine(sd*3,2,sd*7,2,line('ink',1.5)); 
        cv.drawLine(-3,7,3,7,line('ink',1.4)); cv.restore()
    panel(cv,40,back((b-51.9)/.5,1),foot,'mint'); panel(cv,670,back((b-53.9)/.5,1),glass,'yellow'); panel(cv,1300,back((b-55.9)/.5,1),heart,'pink'); films(cv,cur(b,7,8),b,945,130)
def s_p1b(cv,b): # 60..68 tries to leave, feet refuse
    cv.save(); u=(b-60)/8; cam(cv,1.10,1010+60*u,520); living(cv,b,sofa=True,ckx=-9999)
    rect(cv,1560,330,300,560,'ink',1,8); rect(cv,1576,346,268,544,'brick',1,4); rect(cv,1610,390,200,180,'brickd',1,4); rect(cv,1610,610,200,220,'brickd',1,4); cv.drawCircle(1606,600,15,fill('yellow')); rect(cv,1660,285,100,36,'green',1,5); cv.drawLine(1685,303,1735,303,line('cream',6)); cv.drawLine(1722,293,1735,303,line('cream',6)); cv.drawLine(1722,313,1735,303,line('cream',6))
    q=b-60; f=(q%4)/4; A=440 if q<4 else 640; x=700+A*eio(f*2) if f<.5 else 700+A-A*eio(f*2-1); go=f<.5; ph=math.pi*b*2; st=1.0
    p=pose(x=0,y=-2.95-.06*abs(math.sin(ph)),lean=-12 if go else -20,chest=-4,turn=30,head=2,la=-30+30*math.sin(ph),lf=10+30*math.sin(ph),ra=40-30*math.sin(ph) if go else 84,rf=60-30*math.sin(ph) if go else 96,
        lx=-.1+.62*math.sin(ph),ly=-.45*max(0,math.cos(ph)),rx=.1-.62*math.sin(ph),ry=-.45*max(0,-math.cos(ph)),lk=.7,rk=.7,lt=36,rt=36)
    lk=dict(CAST[0],eyes='side' if not go else 'dot',look=1,mouth='flat' if go else 'wob')
    if go==False: lk['eyes']='wide'
    cv.save(); cv.translate(x,960); cv.scale(1,.18); cv.drawCircle(0,0,150,fill('ink',.25)); cv.restore(); figure(cv,p,lk,106,x,930)
    if not go:
        for k in range(4): cv.drawLine(x+110+k*34,935-k*4,x+150+k*34,935-k*4,line('cream',7,.8-.18*k))
    cv.restore(); films(cv,cur(b,9,9),b,118,118,900)
HIC=[68.0,70.0,72.0,73.0]
def couch(cv,b,p,lk,bones=None,panelq=None,ghost=True):
    s=146; ox,oy=960,1010; figure(cv,p,lk,s,ox,oy)
    if panelq is None: return
    px_,py,pw,ph=700,478-(1-panelq)*900,520,430; bg=0x0B1C55
    cv.save(); cv.clipRRect(rrect(px_,py,pw,ph,26),True); cv.drawPaint(fill(bg)); cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((960,py+200),420,[col('sky',.45),col('cobalt',.10)])))
    if panelq>.85: cv.saveLayer(None,skia.Paint(Alphaf=.32,ColorFilter=skia.ColorFilters.Blend(col('sky'),skia.BlendMode.kSrcIn))); figure(cv,p,lk,s,ox,oy); cv.restore()
    cv.restore(); cv.drawRRect(rrect(px_,py,pw,ph,26),line('mint',8)); text(cv,'X-RAY 1807',px_+pw/2,py+ph-20,27,'mint','anton',.5)
    if bones:
        if ghost:
            for k,al in((2,.20),(1,.42)):
                q=dict(bones); q['ra']-=13*k; q['rf']-=24*k; q['la']+=12*k; q['lf']+=22*k; cv.saveLayerAlpha(None,int(255*al)); skeleton(cv,q,s,ox,oy,'mint',bg,False); cv.restore()
        skeleton(cv,bones,s,ox,oy,'cream',bg,False)
def s_p1c(cv,b): # 68..74 hiccups
    h=max([x for x in HIC if x<=b] or [60]); u=b-h; j=math.exp(-5*u)*abs(math.cos(u*9))*(u<1.2); cv.save(); cam(cv,1.02+.04*j,960,540); living(cv,b,60*j); p=dict(P['sit']); p['y']-=.42*j; p['ly']-=.35*j; p['ry']-=.35*j; p['la']-=70*j; p['ra']+=70*j; p['sh']=.2*j
    lk=dict(CAST[0],eyes='wide' if u<.45 else 'dot',mouth='o' if u<.5 else 'flat'); couch(cv,b,p,lk)
    if u<1.1:
        q=back(u/.3,2.5); cv.save(); cv.translate(1230+60*u,330-90*u); cv.rotate(-8); cv.scale(q,q); cv.drawPath(smooth([(-120,-70),(0,-96),(130,-66),(140,40),(20,84),(-60,72),(-150,110),(-118,40)],True,.7),fill('yellow')); glyph(cv,'嗝',0,-4,118,'ink'); cv.restore()
    cv.restore(); films(cv,cur(b,10,10),b,960,112)
BONES=[pose(x=.08,y=-1.98,hip=-16,lean=7,chest=-14,ax=-14,la=-112,lf=-178,ra=128,rf=94,lx=-1.05,rx=1.0),None,pose(x=0,y=-2.02,hip=10,la=-95,lf=-10,ra=95,rf=178,lx=-.9,rx=.9),None,pose(x=0,y=-1.95,hip=0,la=-150,lf=-190,ra=150,rf=190,lx=-.6,rx=.6),None]
BONES[1]=F(BONES[0]); BONES[3]=F(BONES[2]); BONES[5]=dict(BONES[0],la=-60,lf=20,ra=60,rf=-20)
def s_p1d(cv,b): # 74..84 x-ray
    fz=b>81; z=1.02+.03*(b-74)/7 if not fz else 1.05+.55*ein((b-81)/3)
    cv.save(); cam(cv,z,960,540-190*(ein((b-81)/3) if fz else 0)); living(cv,b); f=dance(min(b,81.),BONES,.6); sh=2.4*math.sin(b*40)*(b-81)/3 if fz else 0; f['la']+=sh; f['ra']-=sh; f['head']=0; p=blend(P['sit'],f,eo((b-75)/1.0)) if b>75 else dict(P['sit'])
    lk=dict(CAST[0],eyes='flat',mouth='flat'); 
    if b>82.9: lk.update(eyes='wide',look=0)
    if b>83.5: lk.update(brow=-2,mouth='smile')
    couch(cv,b,P['sit'],lk,p if b>74.6 else None,back((b-73.8)/.7,1),not fz and b>76); cv.restore(); films(cv,cur(b,11,11),b,968,100)
# ============ 3 副歌一 ============
def s_c1a(cv,b): # 84..100 solo, then neighbours join
    e=eo((b-91.6)/.9); z=2.16*(1-e)+1.*e; cx=240*(1-e)+960*e; cy=252*(1-e)+520*e; z*=1+.018*pul(b,6); order={0:-9,1:92.5,4:93.5,2:94,5:94.5,6:95.2,3:96,7:97}
    def it(k):
        lk=CAST[CASTK[k]]; j=order[k]; d=dance(b)
        if k==0: return d,lk,1,-9*tri(b),0
        u=(b-j)/.6
        if u<=0: p=dict(P['still']); p['head']=8*(1 if k in(1,2,3) else -1)*(b>90); return p,dict(lk,eyes='shade' if lk['eyes']=='shade' else('side' if b>88 else 'flat'),look=-1,mouth='flat'),.42,0,0
        return blend(P['still'],d,back(u)),lk,1,9*tri(b)*(1 if k%2 else -1),0
    windows(cv,b,z,cx,cy,it,b<91.5); i=cur(b,12,13); tiles(cv,i,b,960,985 if b<92 else 530,120)
FLO=[(0,0,'sky','cobalt'),(1,2,'mint','green'),(4,1,'pink','plum'),(3,4,'cream','green'),(5,5,'orange','brickd'),(7,3,'sky','cobalt')]
def s_c1b(cv,b): # 100..116 the beat drips down floor by floor
    fh=760; q=(b-100)/3.2; n=int(q); u=q-n; yy=(n+eio((u-.62)/.38))*fh if n<5 else 5*fh; cv.clear(col('brick')); cv.save(); cv.translate(0,-yy+60)
    for i,(who,fur,a,c) in enumerate(FLO):
        if abs(i*fh-yy)>1300: continue
        y=i*fh; t0=100+i*3.2-.3; on=b>t0 or i==0; rect(cv,150,y,1620,fh-60,a); fl=y+fh-130; rect(cv,150,fl,1620,70,c); rect(cv,150,fl-12,1620,12,mix(a,'white',.5))
        cv.save(); cv.clipRect(skia.Rect.MakeXYWH(150,y,1620,fh-60)); cv.save(); cv.translate(150,y); furniture(cv,fur,900,fh-60,fl-y,c); cv.translate(720,0); furniture(cv,(fur+3)%6,900,fh-60,fl-y,c); cv.restore()
        sw=(26 if on else 0)*math.sin(math.pi*b)*(1 if i%2 else -1)*math.exp(-.0*b); cv.save(); cv.translate(960,y); cv.rotate(sw*.55); cv.drawPath(poly([(-70,96),(70,96),(420,900),(-420,900)]),fill('white',.2)); cv.drawLine(0,0,0,40,line('ink',7)); cv.drawPath(poly([(-22,34),(22,34),(82,96),(-82,96)]),fill('cream' if a!='cream' else 'yellow')); rect(cv,-82,90,164,12,mix(c,'ink',.3)); cv.restore()
        if 0<b-t0<1.6: # dust from the ceiling
            for k in range(14): v=b-t0; cv.drawCircle(960+(k-7)*52,y+20+v*v*160+((k*37)%50),7*(1-v/1.6),fill('cream',.8))
        w=b-(t0+.9); lk=CAST[who]; X=960; s=92
        cv.save(); cv.translate(X,fl+16); cv.scale(1,.18); cv.drawCircle(0,0,140,fill('ink',.22)); cv.restore()
        if i==0: figure(cv,dance(b,S('drop','hopup','drop','hopup','-kick','kick')),lk,s,X,fl+12)
        elif w<0: p=dict(P['still']); p['head']=-4; figure(cv,p,dict(lk,eyes='shade' if lk['eyes']=='shade' else('wide' if on else 'flat'),mouth='o' if on else 'flat'),s,X,fl+12)
        else: figure(cv,blend(P['still'],dance(b,SOLO[who]),back(w/.7)),lk,s,X,fl+12)
        cv.restore(); rect(cv,0,y+fh-60,W,60,'brickd'); rect(cv,0,y+fh-60,W,10,'cream',.85); rect(cv,176,y+26,86,56,'cream',1,6); text(cv,f'{18-i}F',219,y+68,40,'brick','anton',.5)
    cv.restore(); i=cur(b,14,15)
    if i is not None: t=LY[i][1]; pr=t.split(' ') if ' ' in t else [t[:4],t[4:]]; vtiles(cv,pr[0],i,b,76,0); vtiles(cv,pr[1],i,b,1844,len(pr[0]))
def s_c1c(cv,b): # 116..132 whole facade as equaliser
    z=1.30-.30*eo((b-116)/2)+.14*eio((b-124)/8)+.02*pul(b,5); cv.save(); cam(cv,z,960,540-60*eio((b-124)/8),2.2*math.sin((b-116)*.39)*clamp((b-124)/3)*.5)
    def lit(r,c):
        h=.9+5.6*max(eq(b,c),.9*eq(b-.15,c),.8*eq(b-.3,c),.68*eq(b-.45,c),.55*eq(b-.6,c),.4*eq(b-.8,c)); v=5-r; return 1 if r==2 else .20+.80*clamp(h-v)
    def gp(r,c): return dance(b+(0 if (r+c)%2 else 8))
    bigwall(cv,b,getp=gp,lit=lit,words=cur(b,16,17) if b<132.2 else None,wrow=2); cv.restore()
def eyes_b(cv,x,y,s,b,lookx,blink,shut=0):
    for q in(-1,1):
        X=x+q*46*s; h=54*s*(0.12 if blink else 1); rect(cv,X-30*s,y-h/2,60*s,h,'cream',1,8*s)
        if not blink: cv.drawCircle(X+lookx*12*s,y+4*s,14*s,fill('ink'))
_tw={}
def nb(i,c):
    if i not in _tw: _tw[i]=tower(4,12,c,mix(c,'ink',.25),i+40,False,(90,100),.0)
    return _tw[i]
def s_c1d(cv,b): # 132..148 the building itself starts to sway, neighbours stare
    e=eio((b-132)/16); z=1.55-.5*eo((b-132)/5); cv.clear(col('cobalt')); cv.save(); cam(cv,z,960,600); cv.drawCircle(1560,170,90,fill('cream'))
    for i in range(40): cv.drawCircle((i*397)%1920,(i*211)%520,2.5+(i%3),fill('cream',.6+.4*math.sin(b+i)))
    look_=.9; amp=eo((b-133)/6); sg=lambda q:math.copysign(abs(tri(b+q))**.6,tri(b+q)); 
    for i,(x,w,h,c) in enumerate([(120,240,700,'plum'),(420,230,560,'green'),(1500,230,600,'plum'),(1800,240,740,'green')]):
        q=clamp((b-143-i*.7)/1.0); bend(nb(i,mix(c,'ink',.25)),cv,x,H+10,w,h*(1-.03*pul(b)*q),20*sg(.5)*q,.4+i); bl=(b*1.3+i*.37)%4<.18; hx=0; eyes_b(cv,x+ (18*sg(.5)*q),H-h+110,1.05,b,(1 if x<960 else -1)*look_ if q<.5 else tri(b),bl)
        cv.drawLine(x-18,H-h+165+0,x+18,H-h+165,line('cream',7)) if q<.5 else cv.drawArc(skia.Rect.MakeXYWH(x-22+18*sg(.5)*q,H-h+145,44,30),10,160,False,line('cream',7))
    def getp(i): return dance(b+(0 if i%3 else 8)) if i%2 else F(dance(b))
    m=tower(4,9,'brick','brickd',11,True,(130,147),.95,getp); bend(m,cv,960,H+14,480,960*(1-.035*pul(b)*amp),-88*sg(.5)*amp,3.4,1.0); cv.restore(); tiles(cv,cur(b,18,19),b,960,985,112)
# ============ 4 间奏：电梯 ============
RIDE=[[0],[0,1],[0,1,2,3,4],[0,1,2,3,4,5,6],[0,1,2,3,4,5,6],[0,1,2,3,4,5,6],[0,1,2,3,4,5,6],[]]; FL=[18,15,12,9,6,6,3,1]
def digits(cv,x,y,t,c='brick',s=64): text(cv,t,x,y,s,c,'anton',.5)
def s_lift(cv,b): # 148..180
    n=min(7,int((b-148)//4)); n=4 if n==5 else n; u=(b-148)-4*n; party=n==4; last=n==7; cv.clear(col('mint')); rect(cv,0,640,W,440,mix('mint','green',.72)); rect(cv,0,632,W,14,'cream'); rect(cv,0,985,W,95,mix('plum','ink',.3)); 
    for k in range(-2,20): cv.drawLine(960+(k-9)*130,985,960+(k-9)*260,1080,line('plum',4))
    jl=(10*math.exp(-6*(u%.5))*(1 if int(b*2)%2 else -1)) if last else 0
    op=eo((u-.45)/.45)*(1-eio((u-3.45)/.45)) if not party else eo((u-.1)/.35)*(1-eio((u-7.45)/.45)); 
    if last: op=0
    OW,OH=1040,800; x0,y0=960-OW/2,985-OH; cv.save(); cv.translate(jl,0); cv.rotate(jl*.05); rect(cv,x0-46,y0-46,OW+92,OH+46,mix('cream','ink',.18),1,6); rect(cv,x0,y0,OW,OH,'dark')
    # floor display
    rect(cv,840,28,240,96,'ink',1,14); fl=FL[n]; prev=FL[n-1] if n else 18; shown=prev+(fl-prev)*eio(u/.5); digits(cv,935,106,('♪' if last and int(b*2)%2 else str(int(round(shown)))) if False else str(int(round(shown))),'brick',78); a=pul(b*2,3); cv.drawPath(poly([(1010,58),(1056,58),(1033,98)]),fill('brick',.35+.65*a))
    cv.save(); cv.clipRect(skia.Rect.MakeXYWH(x0,y0,OW,OH)); 
    disco=party and u<5.0; wallc=['sky',mix('plum','pink',.42)][int(b)%2] if disco else 'pink'
    rect(cv,x0,y0,OW,OH-90,wallc); rect(cv,x0,y0+OH-90,OW,90,mix('plum','ink',.2))
    for k in range(7): rect(cv,x0+k*OW/7+OW/14-3,y0,6,OH-90,mix(wallc,'ink',.12))
    rect(cv,x0+40,y0+430,OW-80,16,'cream'); rect(cv,960-220,y0+16,440,20,'white',1,8); cv.drawPath(poly([(740,y0+36),(1180,y0+36),(1500,985),(420,985)]),fill('white',.16))
    if disco:
        for k in range(6): cv.drawPath(poly([(960,y0+80),(960+math.cos(b*2+k)*1400,985+300*math.sin(k)),(960+math.cos(b*2+k+.16)*1400,985+300*math.sin(k))]),fill(['yellow','mint','sky'][k%3],.35))
        cv.drawLine(960,y0,960,y0+50,line('ink',5)); cv.drawCircle(960,y0+86,42,fill('cream')); 
        for k in range(5): cv.drawArc(skia.Rect.MakeXYWH(960-42+k*8,y0+44,84-k*16,84),0,360,False,line('ink',2))
    who=RIDE[n]; N=len(who); 
    if N:
        back_=[w for i,w in enumerate(who) if N>5 and i%2==1]; front=[w for w in who if w not in back_]
        for row,yy,s in((back_,905,92),(front,962,100)):
            for i,w in enumerate(row):
                xs=960+(i-(len(row)-1)/2)*(OW-(260 if row is back_ else 170))/max(1,min(5,max(len(row),3))) ; lk=dict(CAST[w]); stiff=dict(lk,mouth='flat',eyes='shade' if lk['eyes']=='shade' else 'dot')
                if party:
                    if u<5.0: p=dance(b+w*4,SOLO[w]); L_=lk
                    else: p=dance(153.0+w*4,SOLO[w]); p['spin']=0; L_=dict(lk,eyes='wide' if lk['eyes']!='shade' else 'shade',mouth='o',look=0)
                    if u>6.0: p=blend(p,P['still'],eo((u-6.0)/.35)); L_=stiff if u<6.6 else dict(stiff,eyes='shade' if lk['eyes']=='shade' else 'side',look=[-1,1][i%2])
                else:
                    kk=[0,.35,.8,1.25,0,0,.12][n]*(1 if u>1. else 0); p=twitch(b,kk); L_=stiff
                    if n==1 and 1.2<u<2.6: L_=dict(stiff,eyes='side',look=1 if w==0 else -1)
                    if n==2 and w==2 and 1.8<u<2.8: L_=dict(stiff,eyes='side',look=1)
                    if n==2 and u>1: p['rt']=20+25*max(0,tri(b*2)); p['ry']=-.10*max(0,tri(b*2))
                    if n==3 and u>1: p['x']+=.16*tri(b); p['lean']=5*tri(b); p['hip']=9*tri(b)
                    if n==6: L_=dict(stiff,eyes='shade' if lk['eyes']=='shade' else 'side',look=[-1,1][i%2],mouth='o' if w in(1,5) else 'flat'); p['head']=12*[-1,1][i%2]
                figure(cv,p,L_,s,xs,yy)
                J=solve(p)
                if (n<4 or n==6) : sweat(cv,xs+J['hd'][0]*s,yy+J['hd'][1]*s,s*.62,b+w,2)
    cv.restore()
    if n==6 : 
        for k in range(16): cv.save(); cv.translate(x0+60+(k*193)%(OW-120),y0+((k*97+(b*60))%OH)); cv.rotate(k*40+b*50); rect(cv,-9,-5,18,10,['yellow','brick','cobalt','mint'][k%4]); cv.restore()
    # doors
    dw=OW/2*(1-op); 
    for sd in(-1,1):
        X=x0 if sd<0 else x0+OW-dw; rect(cv,X,y0,dw,OH,mix('sky','cream',.55)); 
        if dw>20: rect(cv,(X+dw-10) if sd<0 else X,y0,10,OH,mix('sky','ink',.35)); rect(cv,X+dw*.12,y0+60,dw*.76,OH-120,mix('sky','cream',.35),1,8)
    if last or (party and u<.1) or (n==3 and u<.4):
        g=.4+.6*abs(tri(b)); rect(cv,955,y0,10,OH,'yellow',g); 
        for k in range(3): rect(cv,955-14*(k+1),y0,10+28*(k+1),OH,'yellow',g*.22)
    if last:
        for k in range(8):
            q=(b*1.0+k/8)%1; X=960+(420+260*q)*(1 if k%2 else -1); cv.save(); cv.translate(X,560-420*q+60*math.sin(k)); cv.rotate(12*tri(b+k)); cv.scale(1+q,1+q); cv.drawCircle(0,0,17,fill('ink',1-q)); cv.drawLine(14,0,14,-64,line('ink',7,1-q)); cv.drawLine(14,-64,38,-50,line('ink',9,1-q)); cv.restore()
    cv.restore()
    # hall furniture
    rect(cv,150,600,120,170,'cream',1,8); cv.drawPath(poly([(185,672),(235,672),(210,630)]),fill('ink',.3)); cv.drawPath(poly([(185,696),(235,696),(210,738)]),fill('brick')); 
    rect(cv,1640,840,150,150,'brick',1,10); 
    for a in(-40,-14,14,40): cv.save(); cv.translate(1715,850); cv.rotate(a+4*tri(b)); cv.drawPath(smooth([(0,0),(-42,-130),(0,-270),(42,-130)]),fill('green')); cv.restore()
    cat(cv,1450,990,1.15,b) if False else cat(cv,230,985,1.5,b)
