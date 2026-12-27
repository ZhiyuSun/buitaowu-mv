"""4K cover base plate, drawn from the film's own art (no text)."""
from core import *
import os
from config import OUT
def base(cv,b=356.0):
    cv.clear(col('pink')); cv.drawCircle(960,560,600,fill('yellow'))
    for k in range(24): cv.save(); cv.translate(960,560); cv.rotate(k*15+4); cv.drawPath(poly([(-14,-660),(14,-660),(46,-1500),(-46,-1500)]),fill('cream',.6)); cv.restore()
    gp=lambda i:(F(P[['up','point','hipR','wave','kick','robot','clap','fan'][(i*5)%8]]) if i%2 else P[['up','point','hipR','wave','kick','robot','clap','fan'][(i*3)%8]])
    back=[tower(4,12,c,mix(c,'ink',.25),i,False,(150,166),.6) for i,c in enumerate(['cobalt','plum','green'])]
    for i,(x,w,h,ph,a) in enumerate([(70,220,640,.4,34),(1850,230,660,3.1,34),(690,170,600,1.4,26),(1250,170,620,.1,26)]): bend(back[i%3],cv,x,H+60,w,h,a,ph)
    c=(230,260); l=tower(3,8,'cobalt',mix('cobalt','ink',.35),5,True,c,.93,gp); r=tower(3,8,'plum',mix('plum','ink',.3),8,True,c,.93,gp); m=tower(4,9,'brick','brickd',11,True,c,.95,gp)
    bend(l,cv,360,H+60,350,900,62,2.9,1.0); bend(r,cv,1560,H+60,350,900,-62,2.9,1.0); bend(m,cv,960,H+60,560,1010,74,3.4,1.0)
    cv.drawPath(smooth([(-60,985),(480,948),(960,935),(1440,948),(1980,985),(1980,1200),(-60,1200)],True,.6),fill(mix('plum','ink',.25)))
    def sh(x,y,s): cv.save(); cv.translate(x,y+.03*s); cv.scale(1,.16); cv.drawCircle(0,0,1.5*s,fill('ink',.35)); cv.restore()
    for w,d,k,x,y,s in [(4,1,'clap',112,1012,76),(3,1,'up',368,1018,84),(6,-1,'up',1552,1018,84),(7,1,'up',1806,1012,78),(1,1,'up',672,1026,86),(2,-1,'clap',1256,1026,86)]:
        p=dict(P[k] if d>0 else F(P[k])); 
        if k in('robot','pump'): p['x']=0
        sh(x+p['x']*s,y,s); figure(cv,p,dict(CAST[w],mouth='open'),s,x,y)
    hero=dict(P['shrug'],x=0,la=-27,lf=-130,ra=27,rf=130,head=9,sh=.12); sh(960,1050,116)
    f=skia.ImageFilters.ColorFilter(skia.ColorFilters.Blend(col('cream'),skia.BlendMode.kSrcIn),skia.ImageFilters.Dilate(8,8)); cv.saveLayer(None,skia.Paint(ImageFilter=f)); figure(cv,hero,CAST[0],106,960,1046); cv.restore(); figure(cv,hero,CAST[0],106,960,1046)
    confetti(cv,37.3,120,8)
if __name__=='__main__':
    s=skia.Surface(3840,2160); cv=s.getCanvas(); cv.scale(2,2); base(cv); s.makeImageSnapshot().save(os.path.join(OUT,'cover_base_4k.png')); 
