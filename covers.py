"""Crop the cover plate for each platform and add the title. Run cover_base.py first."""
from PIL import Image, ImageDraw, ImageFont
import os, subprocess
from config import OUT, need
DST=os.path.join(OUT,'covers'); os.makedirs(DST,exist_ok=True)
B=Image.open(need(os.path.join(OUT,'cover_base_4k.png'),'先运行 python3 cover_base.py')).convert('RGB')
path=subprocess.run(['fc-match','-f','%{file}|%{index}','Noto Sans CJK SC:weight=210'],capture_output=True,text=True).stdout.split('|'); print(path)
FONT=lambda s: ImageFont.truetype(path[0],s,index=int(path[1]) if int(path[1])<20 else 2)
P=[((255,203,61),(26,16,48)),((255,156,194),(197,48,31)),((116,221,190),(19,138,94)),((124,182,255),(35,64,216)),((255,242,218),(240,71,46)),((255,138,31),(255,242,218))]
CREAM=(255,242,218)
def tile(ch,s,k,rot):
    q=3; S=int(s*q); pad=int(S*.16); im=Image.new('RGBA',(S+2*pad,S+2*pad),(0,0,0,0)); d=ImageDraw.Draw(im); a,f=P[k%6]
    d.rounded_rectangle([pad+S*.05,pad+S*.06,pad+S*1.07,pad+S*1.08],S*.09,fill=(26,16,48,120)); d.rounded_rectangle([pad,pad,pad+S,pad+S],S*.09,fill=CREAM); m=S*.06; d.rounded_rectangle([pad+m,pad+m,pad+S-m,pad+S-m],S*.05,fill=a)
    ft=FONT(int(S*.72)); bb=d.textbbox((0,0),ch,font=ft); d.text((pad+S/2-(bb[0]+bb[2])/2,pad+S/2-(bb[1]+bb[3])/2),ch,font=ft,fill=f)
    im=im.rotate(rot,Image.BICUBIC); return im.resize((im.width//q,im.height//q),Image.LANCZOS)
def cover(name,w,h,lines,s,gap,top,lg):
    r=w/h; H=B.height; cw=int(round(H*r)); 
    if cw<=B.width: c=B.crop(((B.width-cw)//2,0,(B.width-cw)//2+cw,H))
    im=c.resize((w,h),Image.LANCZOS).convert('RGBA'); k=0; ys=[]
    for i,t in enumerate(lines):
        W=len(t)*s+(len(t)-1)*gap; y=top+i*(s+lg)
        for j,ch in enumerate(t):
            ti=tile(ch,s,k,(2.4 if k%2 else -2.4)); cx=w/2-W/2+s/2+j*(s+gap); im.alpha_composite(ti,(int(cx-ti.width/2),int(y+s/2-ti.height/2+(5 if k%2 else -5)))); k+=1
        ys.append(y+s)
        assert W<w*.95,(name,W)
    assert ys[-1]<h*.85
    out=os.path.join(DST,f'cover_{name}_{w}x{h}.jpg'); im.convert('RGB').save(out,quality=94,subsampling=0); print(out,Image.open(out).size)
A=['现在不跳舞要干嘛']; T=['现在不跳舞','要干嘛']
cover('B站',1920,1080,A,204,18,62,0); cover('B站',1440,1080,A,152,14,78,0)
cover('视频号',1080,1260,T,172,16,46,20); cover('视频号',1920,1080,A,204,18,62,0)
cover('小红书',1080,1440,T,186,16,58,22)
cover('抖音',1080,1440,T,186,16,58,22); cover('抖音',1920,1080,A,204,18,62,0)
