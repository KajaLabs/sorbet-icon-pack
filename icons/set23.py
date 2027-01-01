# 5.29: Kaja, a bird diving into a tray. Measured on the real icon in the request.
from set2 import *
from set12 import _d
from set22 import _cu
from shapely.geometry import Polygon
_half=_cu((560,292),(535,235),(500,196),(446,168),(474,240),(490,320),(482,413),(360,402),(245,320),(168,178),(196,400),(310,575),(490,624),(505,675),(528,720),(560,770))
_bird=Polygon(_half+[(1120-x,y) for x,y in _half[::-1]]).buffer(0)
def kaja(col='#FFB070',k=.0643,r=.7):
    P=lambda x,y:(54+(x-560)*k,54+(y-562)*k)
    g=Polygon([P(*p) for p in _bird.exterior.coords]).buffer(-.25,join_style=2).buffer(.25+r,24).buffer(-r+.15,24) # tips and corners slightly soft
    a,b=P(280,738); e,f=P(840,916); q=5
    return F('#454C73'),[(_d(g),col),(f'M{a:.2f} {b:.2f}V{f-q:.2f}A{q} {q} 0 0 0 {a+q:.2f} {f:.2f}H{e-q:.2f}A{q} {q} 0 0 0 {e:.2f} {f-q:.2f}V{b:.2f}',col,72*k)]
KAJA=kaja()
