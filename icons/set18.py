# 5.23: VGZ with the colours of its two leaves across the whole icon, and the name in white
from set2 import *
import set11
from fontTools.pens.boundsPen import BoundsPen
from fontTools.svgLib.path import parse_path
_name=[a[0] for a in set11.N11['vgz'][1] if a[1]==W and len(a)==2]
def _bb(ds):
    p=BoundsPen(None); [parse_path(d,p) for d in ds]; return p.bounds
def name(w,x=54,y=54):
    a,b,q,e=_bb(_name); s=w/(q-a); m=(s,0,0,s,x-(a+q)/2*s,y-(b+e)/2*s); return [t for d in _name for t in((tf(d,m),W),(tf(d,m),W,.8))]
YEL,LIME,GREEN,TEAL,MINT='#F3DC6C','#8FC765','#4DA583','#35AFA2','#5CCFC3'
_o=lambda x,y,r:f'M{x-r} {y}A{r} {r} 0 1 0 {x+r} {y}A{r} {r} 0 1 0 {x-r} {y}Z'
VGZ=([*F(GREEN),(_o(12,12,58),LIME),(_o(6,6,42),YEL),(_o(96,96,58),TEAL),(_o(102,102,42),MINT)],name(59))
VGZ_FADE=[YEL,LIME,GREEN,TEAL,MINT]
