# 5.24: Teletekst as its block letters with the four coloured keys, and TwitchCon after the app's real icon
from set2 import *
from set12 import _d
import math
from shapely.geometry import box,Polygon
from shapely.ops import unary_union as U
from shapely.affinity import affine_transform as T_,translate
# Teletekst: letter shapes measured from the real icon
_n=U([box(34,99,57,196),box(80,99,103,196),box(34,99,103,115)])
_o=box(114,99,183,196).difference(box(137,115,160,180))
_s=U([box(193,99,263,115),box(193,99,217,156),box(193,140,263,156),box(240,140,263,196),box(193,180,263,196)])
def _nos(y,w=57):
    k=w/229; f=lambda g:_d(T_(g,[k,0,0,k,54-148.5*k,y-147.5*k]).buffer(-.5).buffer(1,16).buffer(-.5)); return [(f(_n),W),(f(_o),'#F58E92'),(f(_s),W)]
TELETEKST=(F('#454C73'),_nos(48)+[(rr(25.5+i*14.9,67,12.3,6.6,2.2),k) for i,k in enumerate(('#F58E92','#93CBAA','#F7D3A2','#A9D8F2'))])
# TwitchCon, after the real icon in the app: thick letters with cut corners, a grey side that narrows downwards,
# and uneven streaks of pink, lilac and red. Letters are in the pixels of that picture; gaps are wider to stay open when small.
def _cut(g,*c): return g.difference(U([Polygon([(x,y),(x+dx,y),(x,y+dy)]) for x,y,dx,dy in c]))
def _t(x): return _cut(U([box(x,345,x+62,512),box(x,392,x+106,440),box(x,466,x+106,512)]),(x,512,28,-28))
def _c(x,y=392,w=112): return _cut(box(x,y,x+w,y+120).difference(box(x+58,y+48,x+w,y+74)),(x,y,28,28),(x,y+120,28,-28))
def _arch(x,y,top=0): return _cut(box(x,y,x+130,y+120).difference(box(x+54,y+58,x+78,y+120)),(x+130,y,-28,28))
_tw=[_t(158),_cut(box(276,392,458,512).difference(U([box(329,392,353,464),box(382,392,406,464)])),(276,512,28,-28),(458,512,-28,-28)),U([box(470,392,528,512),box(470,345,528,376)]),
     _t(540),_c(658),U([_arch(782,392),box(782,345,836,512)])]
_co=[_c(352,530),_cut(box(476,530,606,650).difference(box(528,574,554,606)),(476,530,28,28),(606,530,-28,28),(476,650,28,-28),(606,650,-28,-28)),_arch(618,530)]
_soft=lambda g,r=5:g.buffer(-r).buffer(2*r,12).buffer(-r)
def _side(gs,f=.8,vx=535,vy=900,n=36):
    g=U(gs).buffer(9,12)
    return U([T_(g,[k,0,0,k,vx*(1-k),vy*(1-k)]) for k in(1-(1-f)*i/n for i in range(n+1))]).buffer(24,12).buffer(-24,12)
_all=_side(_tw+_co); _b=_all.bounds # 3.5 below the measured middle: the wide word on top pulls the eye up
def _put(g,w=61):
    s=w/754; return _d(T_(g,[s,0,0,s,54-(_b[0]+_b[2])/2*s,57.5-(_b[1]+_b[3])/2*s]))
PINK,LILAC,RED,GREY='#FF5FB0','#F7A3E6','#FF6B7C','#626D99'
def _rays(k,n=8): # n equal rays with equal gaps, one of them straight up
    w=180/n; p=lambda t:(54+90*math.sin(math.radians(t)),54-90*math.cos(math.radians(t)))
    return (_d(U([Polygon([(54,54),p(i*2*w-w/2),p(i*2*w+w/2)]) for i in range(n)]).intersection(box(0,0,108,108))),k)
_name=[(_put(_all),GREY),*[(_put(_soft(U(g))),W) for g in(_tw,_co)]]
TWITCHCON=([*F(PINK),_rays('#FF86C6')],_name)
