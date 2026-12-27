from core import *
import part1 as p1, part2 as p2
from part2 import fig,stage
# ============ 8 桥段：想干嘛就干嘛 ============
def act(cv,k,w,h,b):
    s=h*.118; X=w/2; Y=h*.88+h*.045-s*.05; f=lambda p,i,x=X,y=Y,q=s: figure(cv,p,CAST[i],q,x,y)
    if k==0: f(dance(b,S('air','air','-air','air','kick','air','drop','up')),0)
    elif k==1: f(dance(b*.5,S('fan','-fan','fan','-fan','split','split','up','spin')),1)
    elif k==2: # asleep
        rect(cv,w*.16,h*.70,w*.70,h*.16,'cream',1,12); rect(cv,w*.14,h*.52,w*.05,h*.36,'plum',1,6); cv.save(); cv.translate(w*.30,h*.665); cv.rotate(-90); cv.scale(s*.9,s*.9); cv.translate(0,2.9); J=dict(P['still']); figure(cv,J,dict(CAST[4],eyes='down',mouth='o'),1,0,1.75); cv.restore(); rect(cv,w*.36,h*(.60-.012*tri(b*.5)),w*.50,h*(.26+.012*tri(b*.5)),'cobalt',1,18); rect(cv,w*.36,h*.60,w*.50,h*.05,'sky',1,10)
        for q in range(3): u=(b*.25+q/3)%1; text(cv,'Z',w*(.42+.12*u+q*.03),h*(.50-.30*u),h*(.06+.08*u),'ink','anton',.5,1-u)
    elif k==3: # trampoline bed
        rect(cv,w*.18,h*.76,w*.64,h*.07,'brick',1,10); rect(cv,w*.22,h*.83,w*.03,h*.07,'ink'); rect(cv,w*.75,h*.83,w*.03,h*.07,'ink'); j=abs(tri(b)); p=blend(P['drop'],P['jump'],j); p['y']=-2.2-.8*j; p['ly']=-.9*j; p['ry']=-.9*j; f(p,3,X,Y-h*.09-h*.05*j,s*.82)
    elif k==4: # headstand
        cv.save(); cv.translate(X,h*.50); cv.rotate(180+5*tri(b)); p=dict(P['drop' if int(b)%2 else 'split']); p=blend(P['drop'],P['split'],.5+.5*tri(b*.5)); p['la'],p['lf'],p['ra'],p['rf']=-150,-175,150,175; figure(cv,p,CAST[7],s*.95,0,s*2.6); cv.restore()
    elif k==5: # DJ cat
        rect(cv,w*.14,h*.62,w*.72,h*.26,'ink',1,10); 
        for q in(-1,1): cv.save(); cv.translate(X+q*w*.2,h*.62); cv.scale(1,.42); cv.rotate(b*90); cv.drawCircle(0,0,w*.12,fill('plum')); cv.drawCircle(0,0,w*.04,fill('yellow')); cv.drawLine(0,0,w*.11,0,line('cream',4)); cv.restore()
        cat(cv,X-4,h*.60+4*pul(b),w/170,b); 
        for q in range(8): rect(cv,w*(.2+q*.077),h*(.84-.13*eq(b,q)),w*.05,h*.13*eq(b,q)+3,['yellow','pink','mint'][q%3])
    elif k==6: # skeleton
        skeleton(cv,dance(b,S('up','drop','twist','-twist','split','up','kick','-kick')),s,X,Y,'cream','ink')
    elif k==7: f(dance(b,S('robot','robot','-robot','-robot','robot','-robot','air','spin')),5)
    elif k==8: # tea with the plant
        gr=.75+.25*tri(b*.25); rect(cv,w*.60,h*.70,w*.16,h*.18,'brick',1,8)
        for a in(-50,-25,0,25,50): cv.save(); cv.translate(w*.68,h*.71); cv.rotate(a+6*tri(b)); cv.drawPath(smooth([(0,0),(-w*.05,-h*.2*gr),(0,-h*.42*gr),(w*.05,-h*.2*gr)]),fill('green')); cv.restore()
        p=dict(P['tai'],x=0); p['la']=-20; p['lf']=20; p['ra']=70; p['rf']=80; p['y']=-2.9; p['hip']=10*tri(b); p['x']=.12*tri(b); f(p,6,w*.32); rect(cv,w*.50,h*.50,w*.1,h*.08,'cobalt',1,6)
        for q in range(5): u=(b+q/5)%1; cv.drawCircle(w*.60+q*5,h*(.53+.16*u),4,fill('cobalt',1-u))
    elif k==9: f(dance(b,S('scoot','scoot','up','scoot','-scoot','-scoot','drop','-scoot')),2)
    elif k==10: # two people waltz
        a=b*45; dx=math.sin(R(a))*w*.16; p=dict(P['wave'],x=0); f(p,1,X-dx,Y,s*.92); f(F(dict(P['wave'],x=0)),4,X+dx,Y+4,s*.92)
    elif k==11: # still on the phone, foot gives in
        p=dict(P['phone']); p['rt']=16+22*max(0,tri(b*2)); J=solve(p); figure(cv,p,dict(CAST[3],eyes='down',mouth='smile'),s,X,Y); phoneglow(cv,J,s,X,Y,.8)
    elif k==12: # one-line dancer
        pt=p2.hairpts(dance(b,S('hipR','-hipR','up','drop')),X,Y,s); cv.drawPath(smooth([(-10,h*.86)]+pt+[(w+10,h*.86)],False,.52),line('ink',4))
    elif k==13: # broom rock
        cv.save(); cv.translate(X+w*.16+8*tri(b),h*.20); cv.rotate(8*tri(b)); rect(cv,-5,0,10,h*.52,'brickd'); cv.drawPath(poly([(-22,h*.52),(22,h*.52),(40,h*.68),(-40,h*.68)]),fill('yellow')); cv.restore(); f(dance(b,S('pump','-pump','pump','hopup')),7,X-w*.05)
    elif k==14: f(dance(b,S('clap','drop','clap','split','split','clap','spin','kick')),6)
ORD=[1,2,0,7,5,12,3,9,6,4,8,13,10,14,11]; WLS=[2,1,3,4,0,4,1,5,0,2,3,2,1,5,4]
def s_free(cv,b): # 308..322.3
    e=eio((b-308)/14); z=2.0-1.0*eo((b-308.0)/6); cv.save(); cam(cv,z,960+40*math.sin(b*.2),540-60*(1-eo((b-308)/6))); rect(cv,-900,-900,3800,3000,'brick'); pw,ph=384,348
    for r in range(-1,5):
        rect(cv,-900,r*ph-10,3800,10,'brickd')
        for c in range(-1,6):
            x,y=c*pw+18,r*ph+14; w,h=pw-36,ph-44; rect(cv,x-9,y-9,w+18,h+18,'cream',1,8); 
            if 0<=r<3 and 0<=c<5:
                k=r*5+c; cv.save(); room(cv,x,y,w,h,WLS[k],None,None,10*tri(b+k)); cv.clipRRect(rrect(x,y,w,h,7),True); cv.translate(x,y); act(cv,ORD[k],w,h,b); cv.restore()
            else: rect(cv,x,y,w,h,'dark',1,6)
            rect(cv,x-14,y+h+8,w+28,10,mix('cream','ink',.12),1,3)
    cv.restore(); tiles(cv,cur(b,37,37),b,960,985,124)
def s_ganma(cv,b): # 322.3..326 the two characters grow legs
    k=int(b*1)%4; cv.clear(col(['yellow','mint','pink','sky'][k])); t=LY[38][1]; 
    for i in range(16): cv.save(); cv.translate(960,620); cv.rotate(i*22.5+b*10); cv.drawPath(poly([(-10,0),(10,0),(140,-1500),(-140,-1500)]),fill('white',.25)); cv.restore()
    for i,ch in enumerate(t[:2]):
        p=dance(b+i,S('hipR','-hipR','shrug','shrug2','up','drop','kick','-kick')); p=F(p) if i else p; J=solve(p); s=128; x,y=560+i*800,1000; c=['brick','cobalt'][i]; g=lambda q:(q[0]*s+x,q[1]*s+y); q0=back((b-322.4-.25*i)/.4); cv.save(); cv.translate(x,y); cv.scale(q0,q0); cv.translate(-x,-y)
        cx,cy=(J['pel'][0]+J['hd'][0])/2,(J['pel'][1]+J['hd'][1])/2-.2
        for a,m,d,tt in((J['lh'],J['lk'],J['la'],p['lt']),(J['rh'],J['rk'],J['ra'],p['rt'])):
            cv.save(); cv.translate(x,y); cv.scale(s,s); shoe(cv,d,tt,look(shoe='white',sole='ink'),1); cv.restore(); cv.drawPath(poly([g((cx+(a[0]-J['pel'][0])*(.35 if i==0 else 1.5),cy+(1.25 if i==0 else 1.1))),g(m),g(d)],False),line(c,40,corner=60))
        for a,m,d,sd in((J['ls'],J['le'],J['lw'],-1),(J['rs'],J['re'],J['rw'],1)):
            a=(cx+sd*1.2,cy-.3); m=(m[0]+sd*.7,m[1]); d=(d[0]+sd*.85,d[1]); cv.drawPath(poly([g(a),g(m),g(d)],False),line(c,36,corner=60)); cv.drawCircle(*g(d),36,fill('white')); cv.drawCircle(*g(d),36,line('ink',9))
        cv.save(); cv.translate(*g((cx,cy))); cv.rotate(p['lean']+p['chest']*.6); glyph(cv,ch,0,0,430,c); cv.restore(); cv.restore()
def s_break(cv,b): # 326..340 solo with echoes, then one beat each
    cols=['cobalt','plum','green',mix('ink','plum',.35)]
    if b<334:
        n=int((b-326)//2); bg=cols[n%4]; cv.clear(col(bg)); seq=S('hipR','point','spin','drop','runA','-runA','slide','-slide','up','split','jump','kick','-kick','-point','spin','hopup')
        ech=[('yellow',.9),('pink',.72),('mint',.54),('sky',.36),('cream',.18)]; s=112
        for i in range(12): cv.drawCircle(960,560,(12-i)*105+40*pul(b),fill('white',.035))
        for (c,d) in ech[::-1][::-1]:
            pass
        for q,(c,_) in reversed(list(enumerate(ech))):
            d=.16*(q+1); p=dance(b-d,seq); off_=(q+1)*92*math.sin(math.pi*b*.25+.6); 
            for sd in(-1,1): figure(cv,p,look(top=c,sleeve=c,pants=c,shoe=c,sole=c,skin=c,hair=c,hs='mop',eyes='none',mouth='none',open=0,ink=c),s*(1-.05*q),960+sd*(150*(q+1)),965-14*q) if q<4 else None
        fig(cv,dance(b,seq),CAST[0],s*1.06,960,975)
    else:
        n=int(b-334); w=[1,2,5,4,7,6][min(5,n)]; u=b-334-n; bg=['mint','plum','brick','pink','cobalt','sky'][min(5,n)]; cv.clear(col(bg)); 
        for i in range(-6,20): cv.save(); cv.translate(i*170+u*60,0); cv.rotate(18); rect(cv,0,-500,70,2200,'white',.16); cv.restore()
        key=[('split',),('jump',),('robot',),('tai',),('air',),('up',)][min(5,n)][0]; z=1.22-.22*eo(u*2); p=blend(P['drop'],P[key],back(clamp(u/.3))); p['y']+=.1*pul(u,4); cv.save(); cam(cv,z*.98,960,600 if key!='split' else 700); fig(cv,p,CAST[w],128 if key!='jump' else 116,960,985 if key!='jump' else 1010); cv.restore()
# ============ 9 停电 · 倒数 ============
def s_black(cv,b): # 340..352
    fl=b<340.75; keep=[.52,.28,.10][min(2,int((b-340)*4))] if fl else 0
    if 344<=b<348: # torches in the windows
        def it(k):
            p=dict(P['up']); a=36*math.sin(math.pi*(b-344)*.5)*(1 if k%2 else -1); p.update(ra=138+a*.5,rf=162+a,la=-14,lf=6,x=.004*a,lean=-.10*a,head=a*.25,y=-3.0,lx=-.4,rx=.4); p=F(p) if k%2 else p; return p,dict(CAST[CASTK[k]],mouth='smile'),.36,0,0
        p1.windows(cv,b,1.06-.02*(b-344),960,520,it); cv.save(); cam(cv,1.06-.02*(b-344),960,520); s=430*.118
        rect(cv,-300,-300,W+600,H+600,'night',.30)
        for k in range(8):
            p=it(k)[0]; J=solve(p); hnd='lw' if k%2 else 'rw'; x=(k%4)*480+44+196+J[hnd][0]*s; y=(k//4)*560+34+430*.88+430*.045-s*.05+J[hnd][1]*s-10; 
            g=skia.GradientShader.MakeRadial((x,y),210,[col('cream',.42),col('yellow',.10),col('yellow',0)]); cv.save(); cv.clipRRect(rrect((k%4)*480+44,(k//4)*560+34,392,430,8),True); cv.drawPaint(skia.Paint(Shader=g)); cv.restore(); cv.drawCircle(x,y,15,fill('white'))
        cv.restore(); tiles(cv,cur(b,39,39),b,960,530,112); return
    g=[px('现在不跳'),px('舞要干嘛')]; dots=[]; dg=None
    if b>=349: dg=px(str(3-int(clamp(b-349,0,2.99))))
    flash=pul(b,3) if b>=348 else 0
    def colf(r,c,rng):
        z=rng.random()
        if fl: return ('yellow' if z<.4*keep else 'cream' if z<.6*keep else mix('yellow','orange',.4)) if z<keep else None
        if dg is not None:
            rr=(r-1)//2-1; cc=(c-9)//3
            q=3; rr=(r-2)//2; cc=(c-18)//3
            on=0<=rr<12 and 0<=cc<12 and dg.shape[1]>cc and bool(dg[rr,cc]) ; return 'cream' if on else None
        return None
    z=1.06+(.06*flash if b>=348 else 0)-.004*(b-340); cv.save(); cam(cv,z,960,540); facade_px(cv,colf,b=b,sky=mix('cobalt','night',eio((b-340)/1.0)),red=True)
    if b<344.05 or 348<=b<348.4:
        sw=math.sin(math.pi*b*.5)
        for k,r0 in((0,3),(1,17)):
            for rr in range(12):
                for cc in range(48):
                    if g[k][rr,cc]:
                        t=340.2+(k*4+cc//12)*.27
                        if b>t: a=eo((b-t)/.4); x=(W-54*31)/2+(cc+3)*31+15.5+7*sw; y=44+(r0+rr)*32+14.5-3*abs(sw); cv.drawCircle(x,y,24,fill('yellow',.20*a)); cv.drawCircle(x,y,9.5*a,fill('white' if (rr+cc)%3 else 'yellow'))
    cv.restore()
    if b>=348: tiles(cv,cur(b,40,40),b,960,1000,96)
    if b>351.6: cv.drawPaint(fill('white',ein((b-351.6)/.4)))
# ============ 10 副歌三：整座城市 ============
def getc(b): 
    def g(i): h=(i*7919)%97; p=dance(b+(0 if h%3 else 8)); return F(p) if h%2 else p
    return g
FW=['yellow','pink','cream','mint','orange','sky']
def fworks(cv,b,seed=0,ymax=430,r=250,rate=2):
    for k in range(rate*3):
        n=math.floor(b*rate/2)-k; b0=n*2/rate; u=(b-b0)/2.6; rr=random.Random(n*13+seed); x=180+rr.random()*1560; y=70+rr.random()*ymax; firework(cv,x,y,u,r*(.7+.6*rr.random()),FW[n%6],n)
def s_city2(cv,b): # 352..372.3
    if b<358: z=1.55-.55*eo((b-352)/3.5); cx,cy,rot=960,540+(z-1)*110,0
    elif b<364: u=eio((b-358)/6); z=1.62+.10*u; cx,cy=760+420*u,470; rot=-5+10*u
    else: u=eo((b-364)/6); z=1.72-.72*u; cx,cy=960,540-70*(1-u); rot=5*(1-u)
    cv.save(); cam(cv,z*(1+.015*pul(b,6)),cx,cy,rot); f_city(cv,b,getc(b),lambda k:eo((b-(352+[0,4,4,8,10,12][k]))/.8),lambda:fworks(cv,b,3,300,230,2) if b>360 else None); cv.restore(); 
    if b<352.8: cv.drawPaint(fill('white',1-eo((b-352)/.8)))
    tiles(cv,cur(b,40,42),b,960,985,112)
def s_roof(cv,b): # 372.3..388.6 rooftop
    cv.clear(col(mix('plum','pink',.20))); u=(b-372)/16; z=1.16-.16*eo((b-372)/2)+.10*eio((b-380)/8); cv.save(); cam(cv,z*(1+.012*pul(b,6)),960+90*math.sin(u*6.28),560+40*eio((b-380)/8),1.4*math.sin(b*.35))
    fworks(cv,b,7,330,300,2)
    if not hasattr(s_roof,'t'): s_roof.t=[tower(4,12,c,mix(c,'ink',.25),i+60,False,(90,100),.7) for i,c in enumerate(['cobalt','brick','green','orange'])]
    sg=lambda q:math.copysign(abs(tri(b+q))**.6,tri(b+q))
    for i,(x,w,h) in enumerate([(60,220,520),(300,190,420),(520,170,560),(760,150,390),(1140,150,430),(1380,180,590),(1620,200,460),(1870,230,560)]): bend(s_roof.t[i%4],cv,x,800,w,h*(1-.03*pul(b)),34*sg(.5+(i%2)),i*.8); eyes=(i in(0,2,5,7)); p1.eyes_b(cv,x+34*sg(.5+(i%2))*math.sin(i*.8+math.pi*2.4)*.9,800-h*.86,.62,b,tri(b),(b+i)%5<.2) if eyes else None
    rect(cv,-300,700,W+600,60,'cream'); rect(cv,-300,760,W+600,700,mix('brick','ink',.12)); 
    for k in range(-3,24): rect(cv,k*100,712,12,48,mix('cream','ink',.2))
    for k in range(7): cv.drawLine(-300,790+k*k*9,W+300,790+k*k*9,line('brickd',4))
    # roof clutter
    rect(cv,60,470,170,200,mix('sky','ink',.25),1,18); cv.drawPath(poly([(46,474),(244,474),(145,410)]),fill(mix('sky','ink',.45))); rect(cv,80,670,14,90,'ink'); rect(cv,196,670,14,90,'ink')
    cv.drawLine(1830,760,1830,330,line('ink',9)); 
    for k in range(4): cv.drawLine(1830-60+k*8,350+k*36,1830+60-k*8,350+k*36,line('ink',7))
    # string lights
    for a in(0,1):
        pt=[(q*W/16,(250 if a else 330)+90*math.sin(math.pi*((q/16*2)%1))) for q in range(17)]
        if a: cv.drawPath(smooth(pt,False),line('ink',4)); [cv.drawCircle(x,y+13,12,fill(FW[(q+int(b))%6])) for q,(x,y) in enumerate(pt)]
    cat(cv,1745,712,1.4,b); RING=S('step','-runA','step','-runA','up','drop','hopup','clap'); items=[]
    for k,w in enumerate([1,2,3,4,5,6,7]):
        th=2*math.pi*k/7+(b-372)*math.pi/8; d=(1+math.sin(th))/2; items.append((845+205*d,960+720*math.cos(th),.62+.34*d,w,dance(b,RING if math.sin(th)<0 else [F(p) for p in RING])))
    items.sort(key=lambda i:i[0]); done=False
    for y,x,q,w,p in items+[(9999,0,0,None,None)]:
        if not done and y>930:
            done=True; rect(cv,790,850,340,120,mix('ink','plum',.3),1,14); cv.drawCircle(880,912,40,fill('plum')); cv.drawCircle(1040,912,40,fill('plum')); cv.drawCircle(880,912,14+8*pul(b),fill('pink')); cv.drawCircle(1040,912,14+8*pul(b),fill('pink')); fig(cv,dance(b,CH),CAST[0],96,960,852)
        if w is not None: fig(cv,p,CAST[w],92*q,x,y)
    cv.restore(); confetti(cv,b,110,5); tiles(cv,cur(b,43,43),b,960,78,96)
ROOFS=[(960,395,190,20,3,'mint'),(330,350,200,20,3,'cobalt'),(1600,340,210,20,3,'orange'),(640,470,270,29,4,'pink'),(1290,455,280,29,4,'green'),(90,500,260,29,3,'orange'),(1850,490,260,29,3,'sky'),(330,690,400,41,4,'cobalt'),(1600,680,410,41,4,'green'),(960,610,520,47,8,'brick')]
def s_roofs(cv,b): # 381..389 the whole town is up there
    if not hasattr(s_roofs,'t'): s_roofs.t={c:tower(4,12,c,mix(c,'ink',.28),i+90,False,(90,100),.75) for i,c in enumerate(['mint','cobalt','orange','pink','green','sky','brick'])}
    cv.clear(col(mix('plum','pink',.20))); e=eio((b-381.0)/4.2); z=math.exp(math.log(2.3)*(1-e))*(1+.012*pul(b,6)); cv.save(); cam(cv,z,960,540-20*(1-e)); cv.drawCircle(1520,150,84,fill('cream')); fworks(cv,b,7,240,300,2)
    for i,(x,top,w,s,n,c) in enumerate(ROOFS):
        on=clamp((b-381.4-i%5*.0-(9-i)*.18)/.5) if i<9 else 1; j=9*pul(b,4)*s/47; top=top+j; im=s_roofs.t[c]; cv.drawImageRect(im,skia.Rect.MakeXYWH(x-w/2,top,w,w*3.15),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); rect(cv,x-w/2-8,top-6,w+16,14*s/47+6,'cream',1,3)
        dk=.26 if i<3 else .12 if i<7 else 0
        if dk: rect(cv,x-w/2,top+8,w,900,'plum',dk)
        for sd in(-1,1): 
            rect(cv,x+sd*(w/2-6)-2,top-70*s/47,5,70*s/47,'ink'); cv.drawCircle(x+sd*(w/2-6),top-72*s/47,8*s/47,fill(FW[(i+int(b)+sd)%6]))
        ws=[3,1,0,2,5,4,6,7] if n==8 else [(i*3+k*5+1)%8 for k in range(n)]
        if n==8:
            for k,w_ in enumerate([5,4,6,7]): fig(cv,dance(b,CH),CAST[w_],s*.86,x-170+k*113,top-16)
            for k,w_ in enumerate([3,1,2]): fig(cv,dance(b,CH),CAST[w_],s,x+[-205,-105,115][k],top+2)
            fig(cv,dance(b,CH),CAST[0],s*1.14,x+4,top+6)
        else:
            for k,w_ in enumerate(ws):
                p=dance(b+(8 if i%2 else 0),CH); fig(cv,p if k%2 else F(p),CAST[w_],s,x+(k-(n-1)/2)*w*.86/n,top+2)
    cv.restore(); confetti(cv,b,130,5); tiles(cv,cur(b,44,44),b,960,985,112)
def s_mont(cv,b): # 388.6..397 every room we have visited, one beat each
    MUTE[0]=True
    try:
        if b<390: p2.s_hair(cv,b,True)
        elif b<391: p1.s_lift(cv,b-390+166)
        elif b<392: p2.s_v2(cv,b-391+197)
        elif b<393: p2.s_p2a(cv,b-392+226)
        elif b<394: p2.s_c2a(cv,b-393+250)
        elif b<395: p2.s_heat(cv,b-394+303,True)
        elif b<396: p1.s_c1c(cv,b-395+126)
        else: p2.s_c2c(cv,b-396+281)
    finally: MUTE[0]=False
    cv.restoreToCount(2) if False else None; tiles(cv,cur(b,45,45),b,960,985,112)
def s_final(cv,b): # 397..404.2 the whole city as an equaliser
    cv.clear(col('cobalt')); z=2.1-1.1*eio((b-397)/5.5); cv.save(); cam(cv,z,960,780-240*eio((b-397)/5.5)); fworks(cv,b,11,320,330,2)
    if not hasattr(s_final,'t'): s_final.t=[tower(4,14,c,mix(c,'ink',.25),i+80,False,(90,100),.8) for i,c in enumerate(['brick','plum','green','orange','sky','pink'])]
    sg=lambda q:math.copysign(abs(tri(b+q))**.6,tri(b+q))
    for row,(n,y,hh,dk) in enumerate([(14,860,560,.35),(11,980,520,.15),(8,1130,460,0)]):
        for i in range(n+2):
            x=(i-.5)*W/n; h=hh*(.45+.75*eq(b,(i*3+row*5))); c=(i*2+row*3)%6; bend(s_final.t[c],cv,x,y+20,W/n*.86,h,14*sg(.5+(i%2)),i,1.0)
            if dk: pass
        if dk: rect(cv,-900,y-700,4000,900,'cobalt',dk*.55)
    cv.restore(); tiles(cv,cur(b,46,46),b,960,985,124)
# ============ 11 尾奏 ============
def s_out1(cv,b): # 404.2..409.5 lights out, one after another
    k=clamp((b-404)/4.6); keep=(1-math.floor(k*9)/9)**1.4*.85
    def colf(r,c,rng):
        z=rng.random(); q=rng.random(); return ['yellow','cream','yellow',mix('yellow','orange',.4),'pink'][int(q*5)] if z<keep else None
    z=1+.02*(b-404)+ (0 if b<407.5 else 0); u=eio((b-407.3)/1.7); zz=math.exp(math.log(24)*u**1.2); q=(1-1/zz)/(1-1/24) if u>0 else 0; cx=960+(RED[0]-960)*q; cy=540+(RED[1]-540)*q
    cv.save(); cam(cv,(1.0 if u<=0 else zz),cx,cy); facade_px(cv,colf,b=b,sky=mix('cobalt','night',eio((b-404)/4))); cv.restore()
def s_out2(cv,b): # 409.5..418.6 home, sweating, foot still going
    off=b>=413.6; cv.save(); cam(cv,1.12+.015*(b-409),960,600); living(cv,336,0,True,not off); br=.05*math.sin(b*2.2); p=dict(P['sit'],y=-1.95+br,sh=.06+br,la=-34,lf=14,ra=34,rf=-14,head=-6 if b<413 else 4); a=max(0,math.sin(math.pi*b*2-math.pi/2)); p['rt']=14; lk=dict(CAST[0],eyes='happy' if b<412 else 'dot',mouth='open' if b<412 else 'smile')
    lift=.16*max(0,tri(b)); p['ry']=-lift; clockface(cv,1640,240,92,352+ (b-409)*.4)
    cv.save(); figure(cv,p,lk,146,960,1010); J=solve(p)
    if not off: sweat(cv,960+J['hd'][0]*146,1010+J['hd'][1]*146,100,b,3)
    cat(cv,1455,646,1.9,b*(1 if b<415 else 1)); cv.restore()
    if off:
        rect(cv,-300,-300,W+600,H+600,'night',.86*eo((b-413.6)/.12)); bl=(b%2.3)<.13; ex=960+J['hd'][0]*146; ey=1010+J['hd'][1]*146
        if b<417: 
            for sd in(-1,1): cv.drawOval(skia.Rect.MakeXYWH(ex+sd*31-15,ey-6+(12 if bl else 0),30,4 if bl else 30),fill('cream')); 
            if not bl: [cv.drawCircle(ex+sd*31+4,ey+9,7,fill('ink')) for sd in(-1,1)]
        for sd in(-5,5): cv.drawCircle(1455+2.2*tri(b)*1.9+sd*1.9,646-47*1.9,5,fill('yellow'))
        fx=960+J['ra'][0]*146+30; fy=1010+J['ra'][1]*146+26
        cv.save(); cv.translate(fx+30,1016); cv.scale(1,.42); cv.drawCircle(0,0,330,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((0,0),330,[col('cream',.40),col('cream',.12),col('cream',0)]))); cv.restore(); cv.save(); cv.translate(960,1010); cv.scale(146,146); shoe(cv,J['ra'],p['rt'],CAST[0],1); cv.restore()
        for k in range(2): u=(b)%1; cv.drawArc(skia.Rect.MakeXYWH(fx+70+30*k+30*u,960-20*k,50+20*k,60+30*k),-60,110,False,line('cream',7*(1-u)))
    cv.restore()
    if 413.5<b<413.72: cv.drawPaint(fill('white',.25))
    if b>416.9: cv.drawPaint(fill(0x000000,eio((b-416.9)/1.4)))
SC=[(308,322,s_free),(322,326,s_ganma),(326,340,s_break),(340,352,s_black),(352,372,s_city2),(372,381,s_roof),(381,389,s_roofs),(389,397,s_mont),(397,404,s_final),(404,409,s_out1),(409,420,s_out2)]
