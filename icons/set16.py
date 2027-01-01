# 5.21: Sorbet's own icon, and the one for Sorbet Gradient, the Soft gradient theme: the same character with three flavours
from set2 import *
from set12 import _d
from shapely.geometry import Point,Polygon,box,LineString
from shapely.ops import unary_union as U
from shapely.affinity import rotate,translate
INK,WAFER='#454C73','#F5A65B'
_c=lambda x,y,r:Point(x,y).buffer(r,32)
_scoop=U([_c(54,45.5,23.5)]+[_c(x,y,q) for x,y,q in((34.500,59,6.200),(44.600,63,7),(55.500,62,6.600),(65.200,64.500,6.600),(74,59,6.200))]+[box(34.500,50,74,62)]).buffer(2.2).buffer(-4).buffer(1.8)
_cone=Polygon([(34,56),(74,56),(57,104),(51,104)]).buffer(-2).buffer(2)
_cross=U([LineString([(54+m*(d-40),56),(54+m*d,110)]).buffer(1.5) for m in(1,-1) for d in(-14,2,18,34,50)]).intersection(_cone)
_shade=_cone.intersection(U([_scoop,translate(_scoop,0,4.2)]))
def cone(cherry): return [(_d(_cone),A),(_d(_cross),WAFER),(_d(_shade),WAFER),('M61 21Q62 14.500 68 12.500',INK,2.8),(_d(_c(60,23.500,7)),cherry)]
def face(left,right=None): return [(_d(_c(45.6,48,3.3)),INK),(_d(_c(62.4,48,3.3)),INK),('M49 53.500Q54 59.500 59 53.500',INK,3.6),(_d(_c(39.4,54.6,3)),left),(_d(_c(68.6,54.6,3)),right or left)]
_z=lambda L:zoom(L,.84,0,5.500)
_bits=[(42,33,30),(51,28,-40),(56.5,36.5,70),(68,36,-25),(47,39,-70),(72.5,44.5,60),(36,42,80)]
_sprinkles=[(_d(rotate(LineString([(x-1.9,y),(x+1.9,y)]),a,origin=(x,y)).buffer(1.35)),(W,'#8870D4','#FFD97F','#34ADF1')[i%4]) for i,(x,y,a) in enumerate(_bits)]
PACK=(F('#30D1C9'),_z([*cone(P),(_d(_scoop),LP),*_sprinkles,*face(C)]))
_side=lambda x0,x1:_d(_scoop.intersection(rotate(box(x0,-20,x1,130),14,origin=(54,54))))
CUSTOM=(F('#9F87E8'),_z([*cone(P),(_d(_scoop),A),(_side(-20,44.5),C),(_side(63.5,130),G),*face(P,C)]))
