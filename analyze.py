"""Measure the song: kick level per beat, lyric positions in beats, and the equaliser data the film reads."""
import os,re,subprocess,librosa,numpy as np
from config import SONG,LRC,BUILD,EQ,need
need(SONG,'把歌曲放到 assets/song.mp3，或设置 MV_SONG'); need(LRC,'把歌词放到 assets/lyrics.lrc，或设置 MV_LRC')
wav=os.path.join(BUILD,'mono22k.wav'); subprocess.run(['ffmpeg','-v','error','-y','-i',SONG,'-ac','1','-ar','22050',wav],check=True)
y,sr=librosa.load(wav,sr=22050); D=np.abs(librosa.stft(y,n_fft=2048,hop_length=256)); f=librosa.fft_frequencies(sr=sr,n_fft=2048)
B=60/118; T=lambda b:.05+(b+1)*B
r=lambda a,c,i,n:20*np.log10(D[(f>=a)&(f<c)][:,i:i+n].mean()+1e-4)
lo=[]; hi=[]; md=[]
for b in range(0,419):
    i=int(T(b)*sr/256); lo.append(r(30,130,i,14)); md.append(r(200,2000,i,40)); hi.append(r(5000,11000,i,40))
for s in range(0,419,16): print(f'{s:3d} {T(s):6.1f}', ' '.join(f'{v:4.0f}' for v in lo[s:s+16]), '| mid', f'{np.mean(md[s:s+16]):.0f}', 'hi', f'{np.mean(hi[s:s+16]):.0f}')
for n,l in enumerate(open(LRC,encoding='utf-8')):
    m=re.match(r'\[(\d+):([\d.]+)\](.*)',l)
    if m: t=int(m[1])*60+float(m[2]); print(n,round((t-.05)/B-1,1),len(m[3].strip()),end=' ; ')
# per-frame band envelopes at 30fps for equalizer
nF=6400; bands=np.geomspace(40,9000,15); E=np.zeros((nF,14),np.float32)
for k in range(nF):
    i=min(D.shape[1]-1,int((k+.5)/30*sr/256))
    for j in range(14): E[k,j]=20*np.log10(D[(f>=bands[j])&(f<bands[j+1])][:,i:i+3].mean()+1e-3) if ((f>=bands[j])&(f<bands[j+1])).any() else 0
E=(E-np.percentile(E,20,axis=0))/(np.percentile(E,97,axis=0)-np.percentile(E,20,axis=0)); np.save(EQ,np.clip(E,0,1)); print('\nsaved',EQ)
