"""Timeline and renderer.
  film.py sheet OUT.png COLS B1 B2 ...   contact sheet at the given beats
  film.py one B OUT.png                  one full-size frame
  film.py clip FIRST LAST OUT.mp4        frames FIRST..LAST-1, no sound
"""
import sys,subprocess,time,os
from core import *
import part1 as p1,part2 as p2,part3 as p3
SC=[(-9,20,p1.s_intro),(20,28,p1.s_v1a),(28,36,p1.s_v1b),(36,44,p1.s_v1c),(44,52,p1.s_v1d),(52,60,p1.s_p1a),(60,68,p1.s_p1b),(68,74,p1.s_p1c),(74,84,p1.s_p1d),
 (84,100,p1.s_c1a),(100,116,p1.s_c1b),(116,132,p1.s_c1c),(132,148,p1.s_c1d),(148,180,p1.s_lift)]+p2.SC+p3.SC
def grains():
    o=[]
    for k in range(4):
        s=skia.Surface(W,H); s.getCanvas().clear(skia.ColorTRANSPARENT); s.getCanvas().drawPaint(skia.Paint(Shader=skia.PerlinNoiseShader.MakeFractalNoise(.85,.85,2,k+1),Alphaf=.19)); o.append(s.makeImageSnapshot())
    return o
def drawb(cv,b,n,G):
    cv.clear(skia.ColorBLACK); fn=next((f for a,z,f in SC if a<=b<z),None); cv.save()
    if fn: fn(cv,b)
    cv.restoreToCount(1); cv.drawImage(G[(n//2)%4],0,0,skia.SamplingOptions(),skia.Paint(BlendMode=skia.BlendMode.kSoftLight))
def draw(cv,n,G): drawb(cv,bt((n+.5)/FPS),n,G)
if __name__=='__main__':
    G=grains(); s=skia.Surface(W,H); cv=s.getCanvas(); m=sys.argv[1] if len(sys.argv)>1 else ''
    if m not in('sheet','one','clip'): raise SystemExit(__doc__)
    if m=='sheet': # sheet out cols b b b ...
        out,cols=sys.argv[2],int(sys.argv[3]); bs=[float(x) for x in sys.argv[4:]]; w=640; h=360; rows=(len(bs)+cols-1)//cols; S_=skia.Surface(cols*w,rows*h); c=S_.getCanvas(); tt=time.time()
        for i,b in enumerate(bs):
            t0=time.time(); drawb(cv,b,i,G); im=s.makeImageSnapshot(); d=time.time()-t0; c.drawImageRect(im,skia.Rect.MakeXYWH(i%cols*w,i//cols*h,w,h),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); text(c,f'{b:g}  {d*1000:.0f}ms',i%cols*w+8,i//cols*h+24,20,'white','anton')
        S_.makeImageSnapshot().save(out,skia.kPNG)
    elif m=='one': drawb(cv,float(sys.argv[2]),0,G); s.makeImageSnapshot().save(sys.argv[3])
    else:
        a,z,o=int(sys.argv[2]),min(NF,int(sys.argv[3])),sys.argv[4]
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1','-g','60','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for n in range(a,z): draw(cv,n,G); ff.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        ff.stdin.close(); assert ff.wait()==0; os.replace(o+'.tmp.mp4',o)
