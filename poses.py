"""Draw every pose in the library on one sheet: out/poses.png"""
import os
from kit import *
from config import OUT
s=skia.Surface(1920,1080); cv=s.getCanvas(); cv.clear(col('cream')); i=0
for k,p in P.items():
    x=130+(i%8)*235; y=250+(i//8)*265; figure(cv,p,look(top=['yellow','brick','mint'][i%3],hs=['mop','bob','perm','crop','bun','helmet'][i%6],mouth=['smile','open'][i%2]),36,x,y); text(cv,k,x-40,y+24,22,'ink'); i+=1
figure(cv,dict(P['up'],spin=150),look(),36,1800,1045)
s.makeImageSnapshot().save(os.path.join(OUT,'poses.png'))
