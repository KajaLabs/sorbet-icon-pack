# 5.22: Disney+ as its signature D and a plus in another colour
from set2 import *
from set12 import _d
import numpy as np
from shapely.geometry import Point,LineString,MultiPoint
from shapely.ops import unary_union as U
from shapely.affinity import affine_transform
# The D of the logo, drawn as a pen line: x, y and half the width at each point
_swash=[(122,176,17),(82,164,24),(86,128,27),(150,107,33),(250,104,36),(360,120,38),(480,164,41),(600,226,44),(705,306,46),(785,402,47),(825,500,47),(806,585,47),(740,650,45),(650,684,41),(555,692,38),(450,676,35),(350,634,32),(262,576,29),(196,512,28),(222,460,31),(290,432,36),(380,422,40),(480,425,42),(575,442,42),(638,476,41),(640,520,33),(606,538,22)]
_stem=[(398,268,25),(401,340,38),(404,450,43),(405,600,44),(405,704,43)]
def pen(pts,n=14):
    p=np.array(pts,float); q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); out=[]
    for i in range(1,len(q)-2):
        a,b,c_,d=q[i-1:i+3]
        for t in np.arange(0,1,1/n): out.append(.5*((2*b)+(c_-a)*t+(2*a-5*b+4*c_-d)*t*t+(3*b-a-3*c_+d)*t**3))
    out.append(p[-1]); k=[Point(x,y).buffer(r,24) for x,y,r in out]
    return U([U([a,b]).convex_hull for a,b in zip(k,k[1:])])
def place(g,s,x,y): return affine_transform(g,[s,0,0,s,x,y]).simplify(.03)
def plus(x,y,r,w): return U([LineString([(x-r,y),(x+r,y)]),LineString([(x,y-r),(x,y+r)])]).buffer(w/2,24)
D_=U([pen(_swash),pen(_stem)])
def _disney(tile,col,s=.0555,x=23.2,y=34.2,p=(74.6,40.4,5.1,5.4)): return (F(tile),[(_d(place(D_,s,x,y)),W),(_d(plus(*p)),col)])
DISNEY=_disney(B2,SK)
# Zekur as the Z of its name, with the real proportions, and its dot in the lighter teal
from shapely.geometry import Polygon
def _zekur(dot,s=.188,x=33.1,y=54):
    z=Polygon([(-32,-80.5),(168,-80.5),(169,-61),(88,22),(169,22),(169,80.5),(-32,80.5),(-32,61),(51,-26),(-32,-26)]).buffer(-5).buffer(9,24).buffer(-4)
    return (F(T3),[(_d(affine_transform(z,[s,0,0,s,x,y])),W),(_d(Point(x+(169+13+36)*s,y+(80.5-36)*s).buffer(36*s,32)),dot)])
T3='#31A0AC'
ZEKUR=_zekur('#7BE0DC')
