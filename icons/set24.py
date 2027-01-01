# 5.30: Weather, a big sun with a cloud in front
from set2 import *
from set12 import _d
from shapely.geometry import Point,Polygon,box
from shapely.ops import unary_union as U
from shapely.affinity import translate,scale
import math
SUN,CORE='#FFC65C','#FFE08A'
def _cloud(x,y,k=1): # flat base, a small, a large and a middle bump; no dents where they meet
    g=U([Point(-15,1).buffer(10,48),Point(-1,-6).buffer(14.5,48),Point(15,2).buffer(9,48),box(-15,0,15,11)]).buffer(2.2,24).buffer(-2.2,24)
    return translate(scale(g,k,k,origin=(0,0)),x,y)
def _star(x,y,R,r,n=8,q=3): # the eight-pointed sun with soft points
    p=[(x+(R if i%2==0 else r)*math.sin(math.pi*i/n),y-(R if i%2==0 else r)*math.cos(math.pi*i/n)) for i in range(2*n)]
    return Polygon(p).buffer(-q).buffer(2*q,24).buffer(-q,24)
def weather(kind='star',bg='#33ACF0',x=48,y=48,cx=62,cy=67,k=1.08,gap=0):
    cl=_cloud(cx,cy,k); sun=_star(x,y,27.5,20.5) if kind=='star' else Point(x,y).buffer(21,64)
    if gap: sun=sun.difference(cl.buffer(gap,24))
    b=U([sun,cl]).bounds; z=54/(b[2]-b[0]); mid=lambda g:translate(scale(g,z,z,origin=(0,0)),54-(b[0]+b[2])/2*z,54-(b[1]+b[3])/2*z) # 54 wide, centred
    f=[(_d(mid(sun)),SUN if kind=='star' else '#FFD97F')]
    if kind=='star': core=Point(x,y).buffer(14,48); f.append((_d(mid(core.difference(cl.buffer(gap,24)) if gap else core)),CORE))
    return F(bg),[*f,(_d(mid(cl)),W)]
WEATHER=weather(); ROUND=weather('round',x=46,y=46,gap=3)
