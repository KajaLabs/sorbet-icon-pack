# Google set, plus GIPHY. One system for every multicolour Google logo:
# slate tile, the same red / yellow / green / blue, real logo geometry, straight colour joins, no white backing, about 52 wide.
import math
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
from set2 import *
from set2 import R as R0   # the rounded play mark; R is a radius below
N4={}
def put(k,tile,L): N4[k]=(F(tile),L)
def path(g):
    out=''
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type!='Polygon' or p.area<.05: continue
        for r in [p.exterior,*p.interiors]:
            q=list(r.simplify(.02).coords)[:-1]; out+='M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in q)+'Z'
    return out
P_=lambda *v:Polygon(list(zip(v[::2],v[1::2])))
disc=lambda x,y,r:Point(x,y).buffer(r,64)
rnd=lambda g,r:g.buffer(-r,32).buffer(2*r,32).buffer(-r,32)
def wedge(x,y,a,b,R=90):
    n=max(2,int(abs(b-a)/5)); return Polygon([(x,y)]+[(x+R*math.cos(math.radians(a+(b-a)*i/n)),y+R*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)])
def parts(shape,x,y,*W): return [(path(shape.intersection(wedge(x,y,a,b))),col) for a,b,col in W]
at_=lambda r,a:(54+r*math.cos(math.radians(a)),54+r*math.sin(math.radians(a)))

# Google G: one even ring and bar
ring=disc(54,54,26).difference(disc(54,54,16))
g=rnd(unary_union([ring.difference(wedge(54,54,-43,0)),box(54.500,49,79.700,59).intersection(disc(54,54,26))]),1)
blue=unary_union([wedge(54,54,0,47),box(54,48,90,60)])
put('google',S,[(path(g.intersection(wedge(54,54,205,330)).difference(blue)),C),(path(g.intersection(wedge(54,54,155,205))),A),(path(g.intersection(wedge(54,54,47,155))),G),(path(g.intersection(blue)),B)])

# Chrome: three identical blades, each edge touching the white circle
R,r=26,13
def blade(k):
    a0=-90+120*k
    p=[at_(r,a0),at_(R,a0+60)]                       # tangent line out to the rim
    p+=[at_(R,a0+60-i*3) for i in range(1,41)]       # back along the rim, 120 degrees
    p+=[at_(r,a0-120)]+[at_(r,a0-120+i*5) for i in range(1,24)]
    return Polygon(p).buffer(0)
put('chrome',S,[(path(blade(0)),C),(path(blade(1)),A),(path(blade(2)),G),(c(54,54,13.200),W),(c(54,54,10),B)])

# Gmail and Meet: the real logo pieces
def real(k,cx,cy,L): return [(tf(d,(k,0,0,k,54-cx*k,54-cy*k)),col) for d,col in L]
put('gmail',S,real(.6,96,75,[('M58 108H72V74L52 59V102C52 105.300 54.700 108 58 108Z',B),('M120 108H134C137.300 108 140 105.300 140 102V59L120 74Z',G),
 ('M120 48V74L140 59V51C140 43.600 131.500 39.400 125.600 43.800Z',A),('M72 74V48L96 66L120 48V74L96 92Z',C),('M52 51V59L72 74V48L66.400 43.800C60.500 39.400 52 43.600 52 51Z',C2)]))
put('meet',S,real(.61,43.75,36,[('M20.500 20.500H0V51.500H20.500Z',B),('M0 51.500V66C0 69.300 2.700 72 6 72H20.500V51.500Z',B2),('M20.500 0L0 20.500H20.500Z',C),
 ('M63.500 0H20.500V20.500H49.500V36L69.500 19.400V6C69.500 2.700 66.800 0 63.500 0Z',A),('M49.500 36V51.500H20.500V72H63.500C66.800 72 69.500 69.300 69.500 66V53.100Z',G),
 ('M82.600 8.700L69.500 19.400V53.100L82.700 63.900C84.600 65.400 87.500 64 87.500 61.500V11C87.500 8.500 84.600 7.100 82.600 8.700Z',G),('M49.500 36L69.500 53.100V19.400Z',G2)]))

# Maps pin
pin=rnd(unary_union([disc(54,46,19.500),P_(54,46,37.610,56.560,54,82,70.390,56.560)]).buffer(0),2).difference(disc(54,46,7.200))
put('maps',S,parts(pin,54,46,(195,275,C),(275,335,B),(-25,112,G),(112,195,A)))
# Home: one even outline, red roof
h=Polygon([(54,28),(79,49),(79,79),(29,79),(29,49)]); h=rnd(h,4.500); hr=h.difference(h.buffer(-9.500,join_style=2))
put('google_home',S,parts(hr,54,58,(207,333,C),(-27,45,B),(45,135,G),(135,207,A)))
# Lens
put('lens',S,[('M33.500 47V42A8.500 8.500 0 0 1 42 33.500H47',C,8),('M61 33.500H66A8.500 8.500 0 0 1 74.500 42V47',B,8),('M33.500 61V66A8.500 8.500 0 0 0 42 74.500H47',A,8),(c(54,54,9.500),B),(c(70.500,70.500,6.200),G)])
put('google_one',S,[('M58.500 36L42 47',A,11.500),('M58.500 36V73',B,11.500)])
put('assistant',S,[(c(43,46,16.500),B),(c(70.500,53,9.500),C),(c(62,72.500,8),A),(c(73.500,34.500,4.800),G)])
# Google TV: same outline weight, no white panel
t=box(27,32,81,68).buffer(0); t=rnd(t,7); tv=t.difference(t.buffer(-8,join_style=1))
put('google_tv',S,[(path(tv.intersection(box(*b))),k) for b,k in (((0,0,54,50),B),((54,0,108,50),C),((54,50,108,108),A),((0,50,54,108),G))]+[*R0(52.700,50,.6,W),('M44 77H64',W,6)])

# GIPHY: five clean bars and the stepped corner of the real logo
o=unary_union([box(35,28,57,80),box(35,49,73,80),P_(50,28,58,28,58,35,65.500,35,65.500,42,73,42,73,52,50,52)]); o=rnd(o,2)
q=lambda g_:path(o.intersection(g_))
put('giphy',S,[(q(box(35,36,43,72)),G),(q(box(35,72,73,80)),B),(q(box(65,50,73,72)),V),(q(box(35,28,50,36)),A),(q(P_(50,28,58,28,58,35,65.500,35,65.500,42,73,42,73,50,50,50)),P)])
