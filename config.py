"""Input files and working folders. Override the inputs with MV_SONG / MV_LRC."""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))
SONG = os.environ.get('MV_SONG', os.path.join(ROOT, 'assets', 'song.mp3'))
LRC = os.environ.get('MV_LRC', os.path.join(ROOT, 'assets', 'lyrics.lrc'))
BUILD = os.path.join(ROOT, 'build')   # analysis data, chunks
OUT = os.path.join(ROOT, 'out')       # finished film, covers
EQ = os.path.join(BUILD, 'eq.npy')
FONTS = os.path.join(ROOT, 'fonts')
for d in (BUILD, OUT):
    os.makedirs(d, exist_ok=True)
def need(path, hint):
    if not os.path.isfile(path):
        raise SystemExit(f'找不到 {path}\n{hint}')
    return path
