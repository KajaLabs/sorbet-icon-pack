# 5.14: the check of all drawn icons against STYLE.md. Real marks instead of stand-ins, brand colours, newer logos.
from set2 import *
import set10,logos12 as Z
from shapely.geometry import LineString,Polygon
def _d(s):
    return ''.join(''.join(po(*[v for xy in q.coords[:-1] for v in xy]) for q in(g.exterior,*g.interiors)) for g in(getattr(s,'geoms',None) or [s]) if not g.is_empty)
def _fit(d,w,x=54,y=54):   # width w, centred on x, y
    from fontTools.pens.boundsPen import BoundsPen; from fontTools.svgLib.path import parse_path
    p=BoundsPen(None); parse_path(d,p); a,b,q,e=p.bounds; s=w/(q-a); return tf(d,(s,0,0,s,x-(a+q)/2*s,y-(b+e)/2*s))
N12={}; DARK='#454C73'; RED=C2
N12['jlab']=(F(SK),[(c(54,54,26.500),W,5),(_fit(Z.JLAB,33),W)])
# Flightradar24: the radar with its sweep
_w=[at(54,54,27,a) for a in range(104,143,3)]
N12['flightradar24']=(F(B2),[(po(54,54,*[v for p in _w for v in p]),SK),(c(54,54,27),W,5.500),(c(54,54,14.500),W,4.500),(c(54,54,4.500),W),(c(70,38.500,3.300),A),(c(35,51,2.800),W)])
_hex=lambda r,q:_d(Polygon([at(54,54,r-q,a) for a in range(-90,270,60)]).buffer(q))
N12['yt_studio']=(F(C),[(_hex(31.500,5),W),(_hex(19.500,3),C,3.400),*R(55,54,.52,C)])
# Authenticator: Google's six-armed star, in the colours of the Google set
_e=lambda a,r=27:at(54,54,r,a); _arm=lambda a:'M54 54L'+' '.join(f'{v:.2f}' for v in _e(a))
N12['authenticator']=(F(S),[(_arm(180),G,10.500),(_arm(120),C,10.500),(_arm(60),C,10.500),(_arm(240),A,10.500),(_arm(300),B,10.500),(_arm(0),B,10.500),(_d(Polygon([at(54,54,9.500,a) for a in(-90,30,150)]).buffer(.6)),B2)])
# Wallet: cards in a blue pocket
_c=lambda y,h:f'M26 51V{y+8}A8 8 0 0 1 34 {y}H74A8 8 0 0 1 82 {y+8}V51L79 63H29Z'
N12['wallet']=(F(S),[(_c(29,40),G),(_c(37,34),A),(_c(45,34),C),('M26 50.500Q42 55 60 59.500C69 61.700 75 58 82 50.500V71A8 8 0 0 1 74 79H34A8 8 0 0 1 26 71Z',B)])
N12['comfylink']=(F(DARK),[(_fit(Z.COMFY,38,51,40.500),L),(_fit(Z.LINK,56,54,61),SK)])
N12['zekur']=(F(T3),[(_fit(Z.ZEKUR,60),W)])
N12['alexa']=(F(B),[(_fit(Z.ALEXA,52,54,46),W),*set10.smile(54,69,.86,W)])
N12['phone_manager']=(F(G),[(shield(54,54,1.080),W),(half(54,54,1.080),'#DDF0E5'),('M57 38.500L43.500 56.500H52.500L50.500 70L64.500 51.500H55.500Z','#4FA474'),('M57 38.500L43.500 56.500H52.500L50.500 70L64.500 51.500H55.500Z','#4FA474',2)])
# Gemini: the four-point star, straight colour joins like the rest of the Google set
from shapely import affinity
def _star(r=30,q=2.200):
    P=[]
    for k in range(4):
        a,b=at(0,0,r-q,-90+90*k),at(0,0,r-q,90*k); h=at(0,0,5,-45+90*k)
        for i in range(24):
            t=i/24; P.append(tuple((1-t)**3*a[j]+3*(1-t)**2*t*(a[j]*.42+h[j]*.35)+3*(1-t)*t*t*(b[j]*.42+h[j]*.35)+t**3*b[j] for j in(0,1)))
    return affinity.translate(Polygon(P).buffer(q),54,54)
_g=_star(); _k=lambda *p:_d(_g.intersection(Polygon(p)))
N12['gemini']=(F(S),[(_d(_g),B),(_k((54,54),(18,18),(90,18)),C),(_k((54,54),(18,18),(18,90)),A),(_k((54,54),(18,90),(90,90)),G)])
# Videos and Photos: the OnePlus apps' own pictures
_t=Polygon([(41,34),(41,74),(76,54)]).buffer(5.500)
N12['videos']=(F(O),[(_d(_t),W),(_d(_t.intersection(Polygon([(20,90),(20,51),(62,72),(62,90)]))),'#FFDCCB')])
_m=lambda x,y,w,h,q:Polygon([(x-w/2+q,y),(x+w/2-q,y),(x+1.500,y-h+2*q),(x-1.500,y-h+2*q)]).buffer(q)
_a=_m(46,72,31,45,5); _b=_m(68,72,24,30,5)
N12['photos']=(F(N),[(_d(_b),'#B9CBFF'),(_d(_a),W),(c(72,36,6.500),A)])
# Meet: the new yellow camera, on the Google tile
N12['meet']=(F(S),[(_d(Polygon([(66,50),(66,58),(80,68.500),(80,39.500)]).buffer(2.800)),O),(rr(25,33,43,42,9),A),(c(35.500,64.500,4.500),W)])
for k_,f_ in(('authenticator',.9),('yt_studio',.93),('videos',.86),('phone_manager',.95),('meet',.96),('wallet',.97)): N12[k_]=(N12[k_][0],zoom(N12[k_][1],f_))
def recolour(icons):   # same drawings, the brands' own red instead of pink
    for k in('polarsteps','pinterest','rednote'):
        bg,fg=icons[k]; old_=bg[0][1]; N12[k]=(F(RED),[(a[0],RED if a[1]==old_ else a[1],*a[2:]) for a in fg])
    return N12
