from kit import *
W,H=1920,1080
def rrect(x,y,w,h,r=0): return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r)
def rect(cv,x,y,w,h,c,a=1.0,r=0): cv.drawRRect(rrect(x,y,w,h,r),fill(c,a))
WALLS=[('yellow','orange'),('pink','plum'),('mint','green'),('sky','cobalt'),('cream','brick'),('orange','brickd')]
CAST=[look(top='brick',pants='cream',hs='mop',mouth='open',inner='yellow',sole='yellow',flare=.46),                      # 主角
 look(top='pink',pants='plum',hs='perm',hair='cream',skin='skin2',mouth='open',eyes='happy',open=0,stripe='brick',shoe='brick',sole='ink'),   # 奶奶
 look(top='cobalt',pants='ink',hs='helmet',hair='yellow',mouth='smile',inner='yellow',open=1,shoe='yellow'),        # 骑手
 look(top='white',pants='brick',hs='bun',mouth='open',open=0,skirt=1,shoe='ink',sole='ink'),                         # 上班族
 look(top='mint',pants='mint',hs='crop',eyes='flat',mouth='flat',open=0,stripe='white',shoe='pink',sole='pink',skin='skin2'), # 睡衣大叔
 look(top='ink',pants='cobalt',hs='long',hair='brickd',eyes='shade',mouth='smile',inner='pink',shoe='cream'),       # 睡不着的人
 look(top='orange',pants='green',hs='bob',mouth='open',eyes='happy',open=0,shoe='white'),
 look(top='yellow',pants='ink',hs='cap',hair='green',mouth='open',inner='white')]
def furniture(cv,k,w,h,fl,c2):
    d=mix(c2,'ink',.15)
    if k==0: # sofa
        rect(cv,w*.04,fl-h*.24,w*.40,h*.20,d,r=14); rect(cv,w*.02,fl-h*.15,w*.07,h*.13,d,r=10); rect(cv,w*.40,fl-h*.15,w*.07,h*.13,d,r=10)
    elif k==1: # shelf
        for i in range(3): rect(cv,w*.05,h*(.24+i*.16),w*.24,h*.018,d)
        for i in range(9): rect(cv,w*(.06+(i%5)*.042),h*(.24+(i//5)*.16)-h*(.07+.02*(i%3)),w*.03,h*(.07+.02*(i%3)),['brick','cobalt','cream','mint'][i%4])
    elif k==2: # plant
        rect(cv,w*.80,fl-h*.12,w*.12,h*.12,d,r=6)
        for a in(-38,-14,12,36): 
            cv.save(); cv.translate(w*.86,fl-h*.12); cv.rotate(a); cv.drawPath(smooth([(0,0),(-w*.035,-h*.13),(0,-h*.26),(w*.035,-h*.13)]),fill('green')); cv.restore()
    elif k==3: # desk + monitor
        rect(cv,w*.70,fl-h*.24,w*.28,h*.025,d); rect(cv,w*.73,fl-h*.24,w*.02,h*.24,d); rect(cv,w*.93,fl-h*.24,w*.02,h*.24,d); rect(cv,w*.75,fl-h*.40,w*.18,h*.13,'ink',r=6); rect(cv,w*.765,fl-h*.385,w*.15,h*.10,'sky',r=3)
    elif k==4: # fridge
        rect(cv,w*.76,fl-h*.50,w*.18,h*.50,d,r=10); rect(cv,w*.76,fl-h*.34,w*.18,h*.01,'ink',.4); rect(cv,w*.785,fl-h*.45,w*.012,h*.07,'cream'); rect(cv,w*.785,fl-h*.30,w*.012,h*.10,'cream')
    elif k==5: # poster, record
        rect(cv,w*.08,h*.20,w*.20,h*.24,d); cv.drawCircle(w*.18,h*.32,w*.07,fill('cream')); cv.drawCircle(w*.18,h*.32,w*.025,fill(d))
def room(cv,x,y,w,h,i,p=None,lk=None,lamp=0,lit=1.0,sc=None,extra=()):
    cv.save(); cv.clipRRect(rrect(x,y,w,h,w*.02),True); cv.translate(x,y); a,b=WALLS[i%6]; fl=h*.88
    rect(cv,0,0,w,h,a); rect(cv,0,fl,w,h,b); rect(cv,0,fl-h*.02,w,h*.02,mix(a,'white',.5))
    furniture(cv,i%6 if i%6!=3 else 3,w,h,fl,b)
    cv.save(); cv.translate(w*.5,0); cv.rotate(lamp) # lamp + cone
    cone=poly([(-w*.07,h*.07),(w*.07,h*.07),(w*.42,h*1.1),(-w*.42,h*1.1)]); cv.drawPath(cone,fill('white',.20)); cv.drawLine(0,-9,0,h*.03,line(mix(b,'ink',.3),w*.008)); cv.drawPath(poly([(-w*.020,h*.018),(w*.020,h*.018),(w*.075,h*.066),(-w*.075,h*.066)]),fill('cream' if a!='cream' else 'yellow')); rect(cv,-w*.075,h*.061,w*.15,h*.011,mix(b,'ink',.3)); cv.restore()
    if p: 
        s=sc or h*.118; J=solve(p); cv.save(); cv.translate(w*.5,fl+h*.045); cv.scale(1,.18); cv.drawCircle(p['x']*s,0,s*1.5,fill('ink',.22)); cv.restore(); figure(cv,p,lk,s,w*.5,fl+h*.045-s*.05)
    if lit<1: rect(cv,0,0,w,h,'night',1-lit)
    cv.restore()
def ac(cv,x,y,s):
    rect(cv,x,y,86*s,58*s,'cream',r=6*s); cv.drawCircle(x+32*s,y+29*s,22*s,fill(mix('cream','ink',.25))); 
    for k in range(3): cv.save(); cv.translate(x+32*s,y+29*s); cv.rotate(k*60+20); cv.drawLine(-19*s,0,19*s,0,line('ink',4*s)); cv.restore()
    for k in range(4): rect(cv,x+62*s,y+(12+k*10)*s,16*s,4*s,mix('cream','ink',.35))
    rect(cv,x+8*s,y+58*s,8*s,9*s,'ink'); rect(cv,x+68*s,y+58*s,8*s,9*s,'ink')
def laundry(cv,x,y,w,s,seed,sway=0):
    r=random.Random(seed); cv.drawLine(x,y,x+w,y,line('ink',5*s)); q=x+14*s
    while q<x+w-60*s:
        c=r.choice(['mint','pink','yellow','cream','sky']); k=r.randint(0,2); cv.save(); cv.translate(q+24*s,y); cv.rotate(sway*(1+.3*k))
        if k==0: cv.drawPath(poly([(-30*s,0),(30*s,0),(38*s,20*s),(24*s,26*s),(22*s,74*s),(-22*s,74*s),(-24*s,26*s),(-38*s,20*s)]),fill(c)); q+=88*s
        elif k==1: cv.drawPath(poly([(-20*s,0),(20*s,0),(24*s,84*s),(5*s,84*s),(0,26*s),(-5*s,84*s),(-24*s,84*s)]),fill(c)); q+=64*s
        else: rect(cv,-22*s,0,44*s,60*s,c); rect(cv,-22*s,42*s,44*s,7*s,'brick'); q+=62*s
        cv.restore()
def grain(cv,seed=1,a=.07):
    p=skia.Paint(Shader=skia.PerlinNoiseShader.MakeFractalNoise(.85,.85,2,seed),BlendMode=skia.BlendMode.kSoftLight,Alphaf=a*4); cv.drawPaint(p)
def pixels(t,size=12):
    s=skia.Surface(size*len(t),size); c=s.getCanvas(); c.clear(skia.ColorBLACK); f=skia.Font(face('pixel'),12); f.setEdging(skia.Font.Edging.kAlias); f.setSubpixel(False)
    c.drawString(t,0,10,f,skia.Paint(Color=skia.ColorWHITE,AntiAlias=False)); return s.toarray()[:,:,0]>127
def moon(cv,x,y,r): cv.drawCircle(x,y,r,fill('cream'))
def f_title(cv,n=1e9,hot=None):
    cv.clear(col('cobalt')); cv.drawCircle(1700,150,86,fill('cream')); 
    for i,(x,w,h) in enumerate([(-20,130,520),(1800,140,640)]): 
        rect(cv,x,H-h,w,h,mix('cobalt','ink',.45))
        for k in range(40): rect(cv,x+14+(k%4)*30,H-h+20+(k//4)*48,18,26,'yellow' if k%7==3 else 'cobalt',.9 if k%7==3 else .5)
    cols,rows,px,py=54,32,31,32; x0=(W-cols*px)/2; y0=44; rect(cv,x0-20,y0-22,cols*px+40,H,'dark'); rect(cv,x0-30,y0-30,cols*px+60,16,'brick')
    rng=random.Random(4); a,b=pixels('现在不跳'),pixels('舞要干嘛')
    for r in range(rows):
        for c in range(cols):
            on=False
            for g,r0 in((a,3),(b,17)):
                rr,cc=r-r0,c-3
                if 0<=rr<12 and 0<=cc<48: on|=bool(g[rr,cc])
            x,y=x0+c*px+2.5,y0+r*py+2; w,h=px-5,py-7
            if on and rng.random()<n:
                rect(cv,x,y,w,h,rng.choice(['yellow','yellow','cream',mix('yellow','cream',.5),mix('yellow','orange',.25)]))
                if rng.random()<.16: cv.drawCircle(x+w*.5,y+h*.42,4,fill('dark')); rect(cv,x+w*.5-5,y+h*.58,10,h*.42,'dark',r=3)
            else: rect(cv,x,y,w,h,mix('dark','plum',.42 if rng.random()>.12 else .75))
            if rng.random()<.05: rect(cv,x+5,y+h+0,15,8,mix('plum','cream',.45),r=1)
    c,r=51,29; x,y=x0+c*px+2.5,y0+r*py+2; rect(cv,x-3,y-3,px+1,py-1,'brick'); cv.drawCircle(x+13,y+10,4.5,fill('cream')); rect(cv,x+8,y+15,10,11,'cream',r=3)
def sitpose(): return pose(x=0,y=-1.95,la=-20,lf=28,ra=20,rf=-28,lx=-.62,rx=.62,lk=-.8,rk=.8,lt=-12,rt=12)
def f_xray(cv,dance=None,ghost=True):
    cv.clear(col('cobalt')); rect(cv,0,880,W,200,mix('cobalt','ink',.45))
    cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((980,520),900,[col('sky',.55),col('sky',0)])))
    rect(cv,130,110,330,430,'ink',r=8); rect(cv,146,126,298,398,'night')
    rect(cv,196,210,200,314,mix('night','cobalt',.6))
    for i in range(20): rect(cv,214+(i%4)*44,232+(i//4)*58,28,36,'yellow',.95 if i in(2,7,9,16) else .13)
    rect(cv,291,126,8,398,'ink')
    cv.drawCircle(1640,240,92,fill('cream')); cv.drawCircle(1640,240,92,line('ink',12)); cv.drawLine(1640,240,1608,186,line('ink',12)); cv.drawLine(1640,240,1642,170,line('brick',8))
    so='plum'; rect(cv,420,540,1080,310,so,r=60); rect(cv,470,700,980,190,mix(so,'pink',.25),r=36); rect(cv,360,640,150,270,mix(so,'ink',.2),r=54); rect(cv,1410,640,150,270,mix(so,'ink',.2),r=54); rect(cv,420,890,60,40,'ink'); rect(cv,1440,890,60,40,'ink')
    s=146; ox,oy=960,1010; sit=sitpose(); lk=dict(CAST[0]); lk.update(eyes='flat',mouth='flat')
    figure(cv,sit,lk,s,ox,oy)
    px,py,pw,ph=700,478,520,430; bg=0x0B1C55
    cv.save(); cv.clipRRect(rrect(px,py,pw,ph,26),True); cv.drawPaint(fill(bg)); cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((960,680),420,[col('sky',.45),col('cobalt',.10)])))
    cv.saveLayer(None,skia.Paint(Alphaf=.32,ColorFilter=skia.ColorFilters.Blend(col('sky'),skia.BlendMode.kSrcIn))); figure(cv,sit,lk,s,ox,oy); cv.restore(); cv.restore()
    cv.drawRRect(rrect(px,py,pw,ph,26),line('mint',8)); text(cv,'X-RAY 1807',px+pw/2,py+ph-20,27,'mint','anton',.5)
    d=dance or pose(x=.08,y=-1.98,hip=-16,lean=7,chest=-14,ax=-14,la=-112,lf=-178,ra=128,rf=94,lx=-1.05,rx=1.0,lk=-.95,rk=.95)
    if ghost:
        for k,al in((2,.20),(1,.42)):
            q=dict(d); q['ra']-=13*k; q['rf']-=24*k; q['la']+=12*k; q['lf']+=22*k; cv.saveLayerAlpha(None,int(255*al)); skeleton(cv,q,s,ox,oy,'mint',bg,False); cv.restore()
    skeleton(cv,d,s,ox,oy,'cream',bg,False)
WALLK=[3,2,0,4,0,1,3,5]; CASTK=[0,1,2,3,5,4,6,7]
def f_windows(cv,poses=None,looks=None,lamps=None,sway=6,lit=None,deco=True):
    cw,chh=480,560; w,h=392,430; rect(cv,-W,-H,3*W,3*H,'brick')
    for y in range(-280,1400,28): cv.drawLine(-W,y,2*W,y,line('brickd',2,.55))
    for r in range(-1,3): rect(cv,-W,r*chh+chh-40,3*W,16,'brickd')
    for r in range(-1,3):
        for c in range(-1,5):
            x=c*cw+44; y=r*chh+34; main=0<=r<2 and 0<=c<4; k=r*4+c
            rect(cv,x-12,y-12,w+24,h+24,'cream',r=10)
            if main: room(cv,x,y,w,h,WALLK[k],poses[k] if poses else P['point'],looks[k] if looks else CAST[CASTK[k]],lamp=lamps[k] if lamps else (10 if k%2 else -10),lit=1 if lit is None else lit[k])
            else: room(cv,x,y,w,h,(r*3+c+7)%6,None,None,0,.22)
            rect(cv,x-20,y+h+8,w+40,16,mix('cream','ink',.12),r=3)
    if deco: ac(cv,408,470,1.0); laundry(cv,498,512,360,.62,7,sway)
    ac(cv,1368,470,1.0)
def bend(img,cv,x,yb,w,h,amp,ph,freq=1.35,n=40,alpha=None,lean=0):
    """draw image (iw x ih) as a hip-swinging tower; yb = ground"""
    V=[];T=[];I=[]; iw,ih=img.width(),img.height()
    for j in range(n+1):
        t=j/n; e=t**.8; dx=amp*math.sin(ph+t*math.pi*freq*2)*min(1,t*2.2)+lean*t*t; sl=amp*math.cos(ph+t*math.pi*freq*2)*freq*2*math.pi/h*min(1,t*2.2)+2*lean*t/h
        n_=math.hypot(1,sl); ux,uy=1/n_,sl/n_
        for s in(-.5,.5): V.append(skia.Point(x+dx+s*w*ux,yb-t*h+s*w*uy)); T.append(skia.Point((s+.5)*iw,ih*(1-t)))
    for j in range(n):
        a=2*j; I+= [a,a+1,a+2,a+1,a+3,a+2]
    v=skia.Vertices(skia.Vertices.kTriangles_VertexMode,V,T,None,I); sh=img.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); cv.drawVertices(v,skia.Paint(AntiAlias=True,Shader=sh))
def tower(cols,rows,c1,c2,seed,people=True,cell=(150,170),lit=.8,getp=None):
    cw,ch=cell; s=skia.Surface(cols*cw+40,rows*ch+60); cv=s.getCanvas(); cv.clear(col(c1)); r_=random.Random(seed); keys=list(P)
    rect(cv,0,0,cols*cw+40,34,c2)
    for r in range(rows):
        rect(cv,0,r*ch+50+ch-20,cols*cw+40,8,c2)
        for c in range(cols):
            x,y=20+c*cw+16,50+r*ch; w,h=cw-32,ch-42
            if r_.random()<lit:
                rect(cv,x-5,y-5,w+10,h+10,'cream',r=4); p=P[r_.choice(['point','up','hipR','robot','wave','kick','drop','twist'])]; p=flip(p) if r_.random()<.5 else p
                if getp: p=getp(r*cols+c+seed*7)
                room(cv,x,y,w,h,r_.randrange(6),p if people else None,CAST[r_.randrange(8)],lamp=r_.choice([-14,12]),sc=h*.13)
            else: rect(cv,x-5,y-5,w+10,h+10,mix(c1,'cream',.3),r=4); rect(cv,x,y,w,h,'dark',.9,r=3)
    return s.makeImageSnapshot()
_back=[]
def f_city(cv,b=0,getp=None,conf=None,sky=None):
    cv.clear(col('pink')); pul=math.exp(-3.5*(b%1)); cv.drawCircle(960,470,545+38*pul,fill('yellow'))
    for k in range(24):
        cv.save(); cv.translate(960,470); cv.rotate(k*15+b*3.75); cv.drawPath(poly([(-14,-610),(14,-610),(42,-1300),(-42,-1300)]),fill('cream',.55)); cv.restore()
    if not _back: _back.extend(tower(4,12,c,mix(c,'ink',.25),i,False,(90,100),.55) for i,c in enumerate(['cobalt','plum','green']))
    sw=lambda q:math.sin(math.pi*(b+q))  # one hip swing per beat pair
    sg=lambda q:math.copysign(abs(sw(q))**.6,sw(q)); sq=1-.035*pul
    if sky: sky()
    J=conf or (lambda k:1.)
    for i,(x,w,h,ph) in enumerate([(130,190,560,.4),(420,170,660,2.4),(1500,180,640,1.2),(1790,200,580,3.1),(1290,150,520,.1),(640,150,500,1.4)]):
        a=J([3,4,5,3,4,5][i]); im=_back[i%3]; bend(im,cv,x,H+60,w,(h+50)*(1-(1-sq)*a),34*sg(.5+i*.25)*a,ph)
    cell=(120,136); gp=lambda k:(lambda i:getp(i) if J(k)>0 else P['still']) if getp else None
    m=tower(4,9,'brick','brickd',11,True,cell,.93,gp(0)); l=tower(3,8,'cobalt',mix('cobalt','ink',.35),5,True,cell,.9,gp(1)); rr=tower(3,8,'plum',mix('plum','ink',.3),8,True,cell,.9,gp(2))
    bend(l,cv,470,H+60,330,846*(1-(1-sq)*J(1)),60*sg(.5)*J(1),2.9,1.0); bend(rr,cv,1450,H+60,330,846*(1-(1-sq)*J(2)),60*sg(.5)*J(2),.2,1.0); bend(m,cv,960,H+60,460,1026*sq,-80*sg(.5),3.4,1.0)
    r=random.Random(3)
    for i in range(150):
        x=r.random()*W; y0=r.random(); v=.05+.06*r.random(); y=((y0+v*b)%1.1-.05)*H; cv.save(); cv.translate(x+26*math.sin(b*.9+i),y); cv.rotate(r.random()*180+b*60*(r.random()-.3)); cv.scale(1,math.cos(b*2+i)); rect(cv,-9,-5,18,10,r.choice(['brick','cobalt','mint','cream','white','green'])); cv.restore()
def f_hair(cv):
    cv.clear(col('brick')); c='cream'; pts=[(-60,930),(120,905),(200,960)]
    def dancer(p,ox,oy,s):
        J=solve(p); g=lambda q,dx=0,dy=0:(ox+(q[0]+dx)*s,oy+(q[1]+dy)*s); o=[]
        h=J['hd']; o+=[g(J['la'],-.45,.24),g(J['la'],-.02,.16),g(J['lk'],-.10),g(J['lh'],-.12),g(J['mid'],-.34),g(J['ls']),g(J['le'],0,.05),g(J['lw']),g(J['lw'],-.10,-.22),g(J['le'],.06,-.16),g(J['ls'],.12,-.12),g(J['neck'],-.10,-.05)]
        o+=[g(h,-.50,.14),g(h,-.42,-.42),g(h,.10,-.62),g(h,.52,-.22),g(h,.40,.36),g(h,-.02,.52),g(h,.12,.60)]
        o+=[g(J['neck'],.16,.0),g(J['rs'],-.05,-.10),g(J['re'],-.02,-.14),g(J['rw'],.02,-.10),g(J['rw'],.16,.10),g(J['re'],.06,.14),g(J['rs'],-.02,.16),g(J['mid'],.34),g(J['rh'],.14),g(J['rk'],.10),g(J['ra'],.05,.16),g(J['ra'],.50,.24)]; return o
    pts+=dancer(P['hipR'],430,930,108)+[(690,985),(760,905),(830,960)]+dancer(P['point'],1010,930,118)+[(1230,965),(1290,900),(1345,975),(1400,955)]+dancer(P['up'],1590,930,108)+[(1800,965),(1850,840),(1780,800),(1770,900),(1990,880)]
    cv.drawPath(smooth(pts,False,.52),line(c,8.5))
def f_glyph(cv):
    cv.clear(col('yellow')); 
    T='现在不跳舞要干嘛'; keys=['hipR','up','drop','kick','point','wave','twist','robot']; cs=['ink','brick','ink','cobalt','brick','ink','cobalt','ink']
    f=skia.Font(face('black'),215)
    for i,ch in enumerate(T):
        r,c=divmod(i,4); x,y=270+c*460,520+r*510; p=P[keys[i]]; p=flip(p) if i in(5,) else p; J=solve(p); s=74; k=cs[i]
        cv.save(); cv.translate(x,y); cv.scale(s,s); cv.save(); cv.scale(1,.15); cv.drawCircle(0,1.4,1.7,fill('orange',.7)); cv.restore(); cv.restore()
        g=lambda q:(q[0]*s+x,q[1]*s+y); cx,cy=(J['pel'][0]+J['hd'][0])/2,(J['pel'][1]+J['hd'][1])/2-.05; rot=p['lean']+p['chest']*.7
        for a,b,d,t in((J['lh'],J['lk'],J['la'],p['lt']),(J['rh'],J['rk'],J['ra'],p['rt'])):
            cv.save(); cv.translate(x,y); cv.scale(s,s); shoe(cv,d,t,look(shoe='white',sole='ink'),1); cv.restore(); cv.drawPath(poly([g((cx+(a[0]-J['pel'][0])*1.8,cy+.9)),g(b),g(d)],False),line(k,24,corner=40))
        for a,b,d,sd in((J['ls'],J['le'],J['lw'],-1),(J['rs'],J['re'],J['rw'],1)):
            a=(cx+sd*1.05,cy-.35); b=(b[0]+sd*.35,b[1]); d=(d[0]+sd*.42,d[1]); cv.drawPath(poly([g(a),g(b),g(d)],False),line(k,22,corner=40)); cv.drawCircle(*g(d),21,fill('white')); cv.drawCircle(*g(d),21,line('ink',6))
        cv.save(); cv.translate(*g((cx,cy))); cv.rotate(rot); cv.skew(-.05*(1 if i%2 else -1),0); w=f.measureText(ch); cv.drawString(ch,-w/2,79,f,fill(k)); cv.restore()
def shot(fn,name):
    s=skia.Surface(W,H); cv=s.getCanvas(); fn(cv); grain(cv); s.makeImageSnapshot().save(name)
if __name__=='__main__':
    import sys
    for n in (sys.argv[1:] or ['title','xray','windows','city']): shot(globals()['f_'+n],f'out/still_{n}.png')
