# 5.13: a request, drawn after looking at the real icons.
from set2 import *
N11={}
DARK='#454C73'
def _poly(d,k=24):
    "A path as a shapely shape."
    from shapely.geometry import Polygon
    from fontTools.pens.recordingPen import RecordingPen
    r=RecordingPen(); parse_path(d,r); p=[]
    for op,a in r.value:
        if op in('moveTo','lineTo'): p.append(a[0])
        elif op=='curveTo':
            q=[p[-1],*a]; p+=[tuple(sum(b*v[i] for b,v in zip(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3),q)) for i in(0,1)) for t in[(j+1)/k for j in range(k)]]
    return Polygon(p).buffer(0)
def _d(s): return ''.join(po(*[v for xy in g.simplify(.02).exterior.coords[:-1] for v in xy]) for g in(getattr(s,'geoms',None) or [s]) if g.area>.05)
# VGZ: the two leaves and where they overlap, with the name on top
_v=lambda d: tf(d,(.166,0,0,.166,54-200*.166,54-200*.166))
_l=_v('M200 325C110 325 35 240 35 150C35 100 62 75 105 75C190 75 292 165 292 245C292 292 255 325 200 325Z'); _r=_v('M200 325C290 325 365 240 365 150C365 100 338 75 295 75C210 75 108 165 108 245C108 292 145 325 200 325Z')
_n=lambda d: tf(d,(.0415,0,0,.0415,54-145*.166,54-90*.166))   # the name, with the stem that grows out of the G
N11['vgz']=(F(W),[(_l,'#AFCF55'),(_r,'#55C6B8'),(_d(_poly(_l).intersection(_poly(_r))),'#3E9C74'),
 *[z for d in(
  'M40 200H115C135 200 145 212 152 230L219 418L300 215C304 205 308 200 318 200H350C378 200 390 225 380 252L264 530C261 538 256 541 246 541C205 541 170 520 155 485L40 210C37 204 38 200 40 200Z',
  'M680 206C650 190 620 181 583 181C475 181 396 262 396 367C396 472 475 552 583 552C645 552 700 530 735 502V408C735 380 715 367 688 367C672 367 658 371 648 377V453C630 464 608 468 586 468C528 468 486 425 486 367C486 307 528 265 586 265C622 265 650 280 673 303C705 301 722 276 722 247C722 225 714 210 714 190C714 162 732 148 762 148H792C799 136 802 120 802 105C802 76 780 59 750 59C700 59 674 100 674 150C674 170 676 188 680 206Z',
  'M795 200H1020C1055 200 1075 230 1060 262L900 459H1025C1060 459 1078 482 1077 510C1077 520 1075 527 1072 533H830C790 533 770 495 792 465L949 275H835C800 275 785 245 795 200Z')
  for z in((_n(d),W),(_n(d),W,.5))]])
# Eventim NL: the same star, with the Dutch flag as a small badge
_f=rr(62,64.500,21,15,3.200); _e=N2['eventim'][1]
from shapely.geometry import box as _box
_b=[(_f,S,5.800),(_f,W),('M62 69.500V67.700A3.200 3.200 0 0 1 65.200 64.500H79.800A3.200 3.200 0 0 1 83 67.700V69.500Z',C),('M62 74.500V76.300A3.200 3.200 0 0 0 65.200 79.500H79.800A3.200 3.200 0 0 0 83 76.300V74.500Z','#5B83E0')]
N11['eventim']=(F(S),[*_e,*[(tf(z[0],(.8,0,0,.8,82-83*.8,78.500-79.500*.8)),z[1],*(w*.8 for w in z[2:])) for z in _b]])
# QR Scanner: a small rounded code that really scans, in a red scanner frame. It says "Sorbet".
# QR version 1, level H, mask 7, one hexadecimal number per row. After any change, check that it still scans (large and at 116 px).
_rows='1fda7f,105941,17485d,17565d,17585d,105141,1fd57f,300,2413b,b9227,4e089,119ee8,175019,183a,1fc61a,104c23,1745a1,175293,174571,104e50,1fc37a'.split(',')
def _code(size,x=54,y=54):
    from shapely.geometry import box
    from shapely.geometry.polygon import orient
    from shapely.ops import unary_union
    m=size/21; ox,oy=x-size/2,y-size/2; cells=[]
    for j,r in enumerate(_rows):
        for i,v in enumerate(f'{int(r,16):021b}'):
            if v=='1' and not(j<7 and i<7 or j<7 and i>13 or j>13 and i<7): cells.append(box(ox+i*m-.01,oy+j*m-.01,ox+i*m+m+.01,oy+j*m+m+.01))
    k=.42*m; u=unary_union(cells).buffer(-k*.98).buffer(k*.98).union(unary_union([q.buffer(-.36*m).buffer(.36*m) for q in cells])).buffer(.12*m).buffer(-.12*m)
    out=''
    for g in u.geoms:
        g=orient(g.simplify(.025)); out+=''.join(po(*[v for xy in q.coords[:-1] for v in xy]) for q in(g.exterior,*g.interiors))
    L=[(out,DARK)]
    for a,b in((0,0),(14,0),(0,14)):
        p,q=ox+a*m,oy+b*m; L+=[(rr(p+m/2,q+m/2,6*m,6*m,round(1.25*m,2)),DARK,m),(rr(p+2*m,q+2*m,3*m,3*m,round(.75*m,2)),DARK)]
    return L
N11['qr_scanner']=(F(T3),[(rr(31,31,46,46,7),W),*_code(40.500),
 ('M25.500 36V32A6.500 6.500 0 0 1 32 25.500H36M72 25.500H76A6.500 6.500 0 0 1 82.500 32V36M82.500 72V76A6.500 6.500 0 0 1 76 82.500H72M36 82.500H32A6.500 6.500 0 0 1 25.500 76V72',C,4.300)])
# Sound Connect: play triangle and circle, with the circle's three parts
_s=lambda d: tf(d,(.196,0,0,.196,54-218*.196,54-192*.196))
_tri=_poly(_s('M148 46L346 147L148 247Z'))
from shapely.geometry import Point as _P, Polygon as _G
_m=lambda x,y:(54+(x-218)*.196,54+(y-192)*.196)
_c=_P(*_m(171,247)).buffer(88*.196,48); _below=_G([_m(-200,425.500),_m(544,46),_m(544,900),_m(-200,900)])
_w=_c.intersection(_tri); _y=_c.difference(_tri).difference(_below); _o=_c.intersection(_below)
_b=_tri.buffer(-1.6).buffer(1.6)
N11['sound_connect']=(F(DARK),[(_d(_b.difference(_c)),N),(_d(_o),O),(_d(_y),A),(_d(_w),W)])
# FedEx: the one tight word of the logo, with the arrow between E and x
_z=['M'+z for z in mk('fedex',W,64)[0].split('M')[1:]]; _q=[_poly(z) for z in _z]
_word=_q[9]; _x=_q[6].bounds[0]
_dx=54-(_word.bounds[0]+_word.bounds[2])/2; _dy=54-(_word.bounds[1]+_word.bounds[3])/2
_at=lambda d: tf(d,(1,0,0,1,_dx,_dy)); PURPLE='#7658BE'
N11['fedex']=(F(PURPLE),[(_at(_d(_word.intersection(_box(0,0,_x,108)))),W),(_at(_d(_word.intersection(_box(_x,0,108,108)))),O),*[(_at(_z[i]),PURPLE) for i in(5,7,8)]])
for k,f in(('qr_scanner',.85),('sound_connect',.94)): N11[k]=(N11[k][0],zoom(N11[k][1],f))
