# All the drawings. Flat shapes only, one small palette, colour running to the edge of the tile.
import json
import math
from fontTools.svgLib.path import parse_path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import re
from pathlib import Path
S,W,C,P,A,T,G,B='#626D99','#F8FAFC','#FF797C','#FF518E','#FFC689','#31CFCC','#75C597','#33ACF0'
S2,C2,P2,T2,T3,G2,B2='#535D87','#EC676C','#E8437F','#31B8BC','#31A0AC','#60AF83','#2B95D6'
SK,PE,A2,V,V2,M,L,SL,O,N,LP='#5EC9FF','#FFDDB4','#FFB56B','#9D88E8','#8670D4','#977B97','#DDE6F5','#8C97C0','#FF9B6E','#6C8CF5','#FFB3D1'
n=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
c=lambda x,y,r:f'M{n(x-r)} {n(y)}A{n(r)} {n(r)} 0 1 0 {n(x+r)} {n(y)}A{n(r)} {n(r)} 0 1 0 {n(x-r)} {n(y)}Z'
def el(x,y,rx,ry,a=0):
    dx,dy=rx*math.cos(math.radians(a)),rx*math.sin(math.radians(a))
    return f'M{n(x-dx)} {n(y-dy)}A{n(rx)} {n(ry)} {a} 1 0 {n(x+dx)} {n(y+dy)}A{n(rx)} {n(ry)} {a} 1 0 {n(x-dx)} {n(y-dy)}Z'
rc=lambda x,y,w,h:f'M{n(x)} {n(y)}H{n(x+w)}V{n(y+h)}H{n(x)}Z'
rr=lambda x,y,w,h,r:f'M{n(x+r)} {n(y)}H{n(x+w-r)}A{r} {r} 0 0 1 {n(x+w)} {n(y+r)}V{n(y+h-r)}A{r} {r} 0 0 1 {n(x+w-r)} {n(y+h)}H{n(x+r)}A{r} {r} 0 0 1 {n(x)} {n(y+h-r)}V{n(y+r)}A{r} {r} 0 0 1 {n(x+r)} {n(y)}Z'
po=lambda *p:'M'+'L'.join(f'{n(p[i])} {n(p[i+1])}' for i in range(0,len(p),2))+'Z'
at=lambda x,y,r,a:(x+r*math.cos(math.radians(a)),y+r*math.sin(math.radians(a)))
def arc(x,y,r,a,b):
    p,q=at(x,y,r,a),at(x,y,r,b); return f'M{n(p[0])} {n(p[1])}A{r} {r} 0 {int(abs(b-a)>180)} {int(b>a)} {n(q[0])} {n(q[1])}'
def tf(d,m):
    p=SVGPathPen(None,ntos=n); parse_path(d,TransformPen(p,m)); return p.getCommands()
def rot(d,a,x=54,y=54):
    k,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return tf(d,(k,s,-s,k,x-k*x+s*y,y-s*x-k*y))
def star(x,y,R,r,k=5,a=-90): return po(*[v for i in range(2*k) for v in at(x,y,r if i%2 else R,a+i*180/k)])
star4=lambda x,y,R:f'M{x} {y-R}Q{n(x+R*.12)} {n(y-R*.12)} {x+R} {y}Q{n(x+R*.12)} {n(y+R*.12)} {x} {y+R}Q{n(x-R*.12)} {n(y+R*.12)} {x-R} {y}Q{n(x-R*.12)} {n(y-R*.12)} {x} {y-R}Z'
def heart(x,y,s): return tf('M0 9C-14 0 -11 -10 -5 -10C-2 -10 0 -8 0 -6C0 -8 2 -10 5 -10C11 -10 14 0 0 9Z',(s,0,0,s,x,y))
def gear(x,y,R,r,k=8):
    p=[]
    for i in range(k):
        b=i*360/k; w=360/k
        for rr_,o in((r,-.32),(R,-.2),(R,.2),(r,.32)): p+=at(x,y,rr_,b+o*w)
    return po(*p)
n5=lambda v:f'{v:.5f}'
MARKS=Path(__file__).parent/'marks'
def mk(name,col,size=46,x=54,y=54):
    "A brand mark from Simple Icons (CC0), centred on x,y."
    d=re.search(r' d="([^"]+)"',(MARKS/f'{name}.svg').read_text())[1]
    b=BoundsPen(None); parse_path(d,b); x0,y0,x1,y1=b.bounds; k=size/max(x1-x0,y1-y0)
    return (tf(d,(k,0,0,k,x-k*(x0+x1)/2,y-k*(y0+y1)/2)),col)
TRACED=json.loads((MARKS/'traced.json').read_text())
def tr(name,cols,size=52,x=54,y=54,line=0):
    "A brand's real logo, traced from its app icon: layers share one frame, longest side = size, centred on x,y."
    ds=[d for k in name.split('+') for d in TRACED[k]]; b=BoundsPen(None)
    for d in ds: parse_path(d,b)
    x0,y0,x1,y1=b.bounds; k=size/max(x1-x0,y1-y0); m=(k,0,0,k,x-k*(x0+x1)/2,y-k*(y0+y1)/2); out=[]
    for d,col in zip(ds,cols):
        p=tf(d,m); out.append((p,col))
        if line: out.append((p,col,line))
    return out
def soft(d,r):
    "Round every corner of a filled path by about r units, keeping parts too thin to round."
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    from fontTools.pens.recordingPen import RecordingPen
    rec=RecordingPen(); parse_path(d,rec); rings=[]; cur=None
    for op,a in rec.value:
        if op=='moveTo': cur=[a[0]]; rings.append(cur)
        elif op=='lineTo': cur.append(a[0])
        elif op=='curveTo':
            p=cur[-1]; q=a
            for i in range(1,13):
                t=i/12; u=1-t; cur.append(tuple(u**3*p[j]+3*u*u*t*q[0][j]+3*u*t*t*q[1][j]+t**3*q[2][j] for j in(0,1)))
        elif op=='qCurveTo':
            pts=list(a)
            for i in range(len(pts)-1):
                c0=pts[i]; en=pts[i+1] if i==len(pts)-2 else tuple((pts[i][j]+pts[i+1][j])/2 for j in(0,1)); p=cur[-1]
                for k in range(1,11):
                    t=k/10; u=1-t; cur.append(tuple(u*u*p[j]+2*u*t*c0[j]+t*t*en[j] for j in(0,1)))
    g=None
    for ring in rings:
        if len(ring)<4: continue
        p=Polygon(ring).buffer(0); g=p if g is None else g.symmetric_difference(p)
    out=g.buffer(-r,quad_segs=12).buffer(r,quad_segs=12)
    thin=g.difference(g.buffer(-r).buffer(r*1.45))
    keep=[t for t in getattr(thin,'geoms',[thin]) if t.area>r*r*1.2]
    if keep: out=unary_union([out,*[t.buffer(r*.35,quad_segs=8).intersection(g) for t in keep]])
    # Inner corners get a smaller radius, and none at all if that would close a gap.
    parts=lambda o:[len(p.interiors) for p in getattr(o,'geoms',[o])]
    shut=out.buffer(.4*r,quad_segs=8).buffer(-.4*r,quad_segs=8)
    if sorted(parts(shut))==sorted(parts(out)) and shut.area-out.area<.012*out.area: out=shut
    out=out.simplify(.025); path=''
    for poly in getattr(out,'geoms',[out]):
        for ring in(poly.exterior,*poly.interiors): path+='M'+'L'.join(f'{n(x)} {n(y)}' for x,y in list(ring.coords)[:-1])+'Z'
    return path
def cut(a,b,r=0):
    "The part of path a inside path b (straight-edged result); b's corners rounded by r first."
    from shapely.geometry import Polygon
    def poly(d):
        g=None
        for q in soft(d,.01).split('M')[1:]:
            p=Polygon([tuple(map(float,v.split())) for v in q.rstrip('Z').split('L')]).buffer(0); g=p if g is None else g.symmetric_difference(p)
        return g
    g=poly(a).intersection(poly(soft(b,r) if r else b)); out=''
    for p in getattr(g,'geoms',[g]):
        for ring in(p.exterior,*p.interiors): out+='M'+'L'.join(f'{n(x)} {n(y)}' for x,y in list(ring.coords)[:-1])+'Z'
    return out
shield=lambda x,y,s:tf('M0 -26L22 -18V0C22 14 12 22 0 27C-12 22 -22 14 -22 0V-18Z',(s,0,0,s,x,y))
half=lambda x,y,s:tf('M0 -26L22 -18V0C22 14 12 22 0 27Z',(s,0,0,s,x,y))
plane=lambda x,y,s,a:rot(tf('M0 -20Q3.5 -20 3.5 -14V-6L20 5V10L3.5 5V13L8 17V20L0 18L-8 20V17L-3.5 13V5L-20 10V5L-3.5 -6V-14Q-3.5 -20 0 -20Z',(s,0,0,s,x,y)),a,x,y)
play=lambda x,y,s:tf('M-7 -10V10L11 0Z',(s,0,0,s,x,y))
def pad(x,y,col,bg,dot): return [(rr(x-26,y-14,52,28,14),col),(c(x-17,y+9,9),col),(c(x+17,y+9,9),col),(f'M{x-14} {y-6}V{y+6}M{x-20} {y}H{x-8}',bg,4),(c(x+11,y+3,3),dot),(c(x+18,y-3,3),dot)]
def wen(x,y,col,k=1): return (tf('M0 -10V-7',(k,0,0,k,x,y))+tf('M-9 -5H9',(k,0,0,k,x,y))+tf('M5 -5Q1 6 -9 10',(k,0,0,k,x,y))+tf('M-5 -5Q-1 6 9 10',(k,0,0,k,x,y)),col,3*k)
house=lambda:'M54 25L86 53H77V80H31V53H22Z'
def build(text):
    X=lambda s,x,y,h,col,w=None:(text(s,x,y,h,w),col)
    F=lambda *cs:[('M0 0H108V108H0Z',cs[0])]+list(cs[1:])
    sect=lambda a,b,col:(po(54,54,*at(54,54,95,a),*at(54,54,95,(a+b)/2),*at(54,54,95,b)),col)
    env=lambda x,y,w,h,c1,c2:[(rr(x,y,w,h,5),c1),(f'M{x+3} {y+2}L{x+w/2} {n(y+h*.58)}L{x+w-3} {y+2}',c2,4)]
    I={}
    I['discord']=F(V),[mk('discord',W,52)]
    I['chrome']=F(W,sect(-150,-30,C),sect(-30,90,A),sect(90,210,G)),[(c(54,54,20),W),(c(54,54,14.5),B)]
    I['gmail']=F(W),[('M27 42V77',B,10),('M81 42V77',G,10),('M27 38L54 59L81 38',C,10)]
    I['tiktok']=F(S),[mk('tiktok',T,44,51,52.5),mk('tiktok',P,44,57,55.5),mk('tiktok',W,44)]
    I['teletekst']=F(S,(rc(0,0,108,35),B)),[X('101',36,28,9,W),(rc(28,42,34,6),A),(rc(28,52,52,6),W),(rc(28,62,42,6),W)]+[(rc(28+i*14,74,10,6),k) for i,k in enumerate((C,G,A,T))]
    I['reddit']=F(O),[('M54 46L58 28L71 31',W,3.5),(c(72,31,5.5),W),(c(27,57,7.5),W),(c(81,57,7.5),W),(el(54,65,28,20),W),(c(43,61,5),O),(c(65,61,5),O),('M43 73Q54 80 65 73',O,3.5)]
    I['whatsapp']=F(G),[mk('whatsapp',W,50)]
    I['outlook']=F(B),env(38,34,44,36,W,L)+[(rr(24,44,28,28,5),S),(c(38,58,7),S),('M38 51A7 7 0 1 1 38 65A7 7 0 1 1 38 51Z',W,4)]
    I['albert_heijn']=F(SK),[('M30 46L62 28L81 45L76 80L33 77Z',W),('M30 46L62 28L81 45L76 80L33 77Z',W,5),X('ah',54.5,58,23,B2)]
    I['aliexpress']=F(C,(rc(0,0,108,40),C2)),[('M36 47A18 18 0 0 0 72 47',W,5.5),(c(36,47,5),W),(c(72,47,5),W)]
    I['alexa']=F(B),[(c(54,57,28),S),(el(54,45,19,8.5),S2),(el(54,45,19,8.5),SK,4.5)]
    I['amazon']=F(A,(rc(44,0,20,40),PE)),[('M32 60Q54 77 75 61',S,5.5),('M65 59L76 60L73 70',S,5.5)]
    I['assistant']=F(W),[(c(43,45,17),B),(c(69,57,9.5),C),(c(61,76,8),A),(c(77,39,4.5),G)]
    I['authenticator']=F(B),[('M42 48V39A12 12 0 0 1 66 39V48',SK,6.5),(rr(32,45,44,35,9),W),(c(54,57,5.5),S),('M43 73A11 9 0 0 1 65 73Z',S)]
    I['authy']=F(C),[('M31 64L45 48Q53 40 61 48L65 53',W,8),('M77 44L63 60Q55 68 47 60L43 55',W,8)]
    I['bol']=F(N),[X('bol',47.5,52,24,W,49),(c(78.5,60.5,3.8),W)]
    I['balatro']=F(S),[(c(54,64,18),W),('M31 62Q18 36 38 30Q51 36 54 56Z',B),('M77 62Q90 36 70 30Q57 36 54 56Z',C),('M36 60Q44 34 54 24Q64 34 72 60Q54 50 36 60Z',A),(c(54,24,4.5),W),(c(33,31,4.5),A),(c(75,31,4.5),A),(c(47,66,3),S),(c(61,66,3),S),('M46 73Q54 80 62 73',P,3.5)]
    I['battlenet']=F(B),[mk('battledotnet',W,54)]
    I['berichtenbox']=F(S,(rc(0,44,108,64),W)),[('M0 44H108L54 76Z',L),(rc(46,0,16,40),B),(c(54,66,11),A),(star(54,66,6.5,2.8),W)]
    I['bitwarden']=F(B),[(shield(54,54,1.1),W),(half(54,54,1.1),L)]
    I['bluesky']=F(SK),[mk('bluesky',W,54)]
    I['brave']=F(O),[mk('brave',W,52)]
    I['browser']=F(S),[(c(54,54,21),SK),(el(54,54,34,10,-20),A,4.5),(rot('M33 54A21 21 0 0 1 75 54Z',-20),SK),(c(33,32,2.5),W),(c(78,76,2.5),W)]
    I['calculator']=F(T,(rc(54,0,54,54),W),(rc(0,54,54,54),W),(rc(54,54,54,54),A)),[('M37 30V46M29 38H45',W,5),('M63 38H79',S,5),('M31 64L43 76M43 64L31 76',S,5),('M63 66H79M63 75H79',W,5)]
    I['calendar']=F(W,(rc(0,0,108,40),C)),[(c(41,29,4),W),(c(67,29,4),W),X('14',54,63,24,S)]
    I['camera']=F(S),[(c(54,56,26),W),(c(54,56,19.5),SK),(c(54,56,11),S2),(c(48,50,4),W),(c(77,32,3.5),A)]
    I['capcut']=F(W),[('M80 37L32 62V66Q32 72 38 72H64',S,6.5),('M80 71L32 46V42Q32 36 38 36H64',S,6.5)]
    knot=rr(33,43.5,42,21,10.5)
    I['chatgpt']=F(T3),[(rot(knot,a),W,4.6) for a in(30,90,150)]
    I['claude']=F(O),[mk('claude',W,54)]
    I['clock']=F(S),[(c(54,54,29),W),('M54 54L41 46',S,5.5),('M54 54L68 39',S,4),('M54 54V74',P,2.6),(c(54,54,4),P)]
    I['clone_phone']=F(T),[(rr(29,27,28,46,6),T3),(rr(49,36,28,46,6),W),('M57 59H69M64 53L70 59L64 65',S,4)]
    I['comfylink']=F(S),[('M40 40C62 40 46 68 68 68',W,5),(rr(26,28,24,24,6),A),(rr(58,56,24,24,6),P),(c(38,40,4.5),W),(c(70,68,4.5),W)]
    I['community']=F(C),[('M44 66L38 82L58 66Z',W),(rr(26,28,56,41,10),W),X('1+',54,48.5,19,C)]
    I['compass']=F(W),[(c(54,54,31),T),(c(54,54,24),T2)]+[(rot('M46 54L54 30L62 54Z',45),P),(rot('M46 54L54 78L62 54Z',45),W)]
    I['contacts']=F(A,(rc(81,0,27,41),C),(rc(81,41,27,26),T),(rc(81,67,27,41),B)),[(c(49,46,12),W),('M25 90V84A24 21 0 0 1 73 84V90Z',W)]
    I['crayon']=F(V),[('M36 108V48H72V108Z',A),('M40 48L49 27H59L68 48Z',A2),(rc(36,48,36,6),W),(c(46,65,3.5),S),(c(62,65,3.5),S),('M46 74Q54 81 62 74',S,3.5)]
    I['deviantart']=F(S),[mk('deviantart',G,50)]
    I['digid']=F(O,(rc(0,71,108,40),S)),[X('DigiD',54,50,40,W,60)]
    I['disney_plus']=F(S),[('M21 62Q50 6 85 46',W,3),(star4(84,46,7),A),('M30 90V66H38V58L43 50L48 58V52L54 40L60 52V58L65 50L70 58V66H78V90Z',SK),('M48 90V78A6 6 0 0 1 60 78V90Z',S)]
    I['docs']=F(B),[('M34 26H62L76 40V82H34Z',W),('M62 26L76 40H62Z',L),('M43 52H67M43 61H67M43 70H59',B,4)]
    I['drive']=F(W),[(po(46,29,62,29,85,68,69,68),A),(po(46,29,54,43,32,80,23,66),G),(po(39,66.5,85,68,77,80.5,31,80.5),B)]
    I['edge']=F(W),[('M25 58A29 29 0 0 1 83 54C83 66 72 67 63 65Q70 58 63 50C54 40 34 44 25 58Z',T),('M25 58C32 47 49 45 53 50C43 60 53 77 76 73A29 29 0 0 1 25 58Z',B)]
    I['eneco']=F(C),[X('E',63,54,36,W),(c(36,40,7),A),(c(30,57,4.5),PE),(c(39,69,5.5),P)]
    I['epic_games']=F(S),[mk('epicgames',W,52)]
    I['eventim']=F(S),[(star4(52,56,30),A),(star4(77,33,8),W)]
    I['fedex']=F(V),[X('Fed',54,41,21,W),X('Ex',54,69,21,A)]
    I['files']=F(C,(rc(52,30,60,78),A),('M0 108V38H40L46 45H108V108Z',G),('M0 108V56H54L60 49H108V108Z',B)),[(rr(42,70,24,7,3.5),W)]
    I['filmstaden']=F(C2),[(c(54,54,29),W),(c(54,54,23),C2),X('F',55,54,25,W)]
    I['find_hub']=F(W),[(arc(54,54,25,-85,-5),C,8.5),(arc(54,54,25,5,85),A,8.5),(arc(54,54,25,95,175),G,8.5),(arc(54,54,25,185,265),B,8.5),(c(54,54,10),B)]
    I['flightradar24']=F(S),[(c(54,54,31),S2),(c(54,54,20),S),(po(54,54,*at(54,54,31,-100),*at(54,54,33,-72),*at(54,54,31,-45)),T),(plane(54,55,1.1,45),A)]
    I['game_assistant']=F(G),pad(54,51,W,S,P)
    q=lambda a:rot('M54 54V22Q57.8 50.2 86 54Z',a)
    I['gemini']=F(W),[(q(0),B),(q(90),G),(q(180),A),(q(270),C)]
    I['giphy']=F(S),[('M36 31V77',G,8.5),('M36 77H72',B,8.5),('M72 77V50',V,8.5),('M36 31H56',A,8.5),('M58 31V46H72',P,8.5)]
    I['google']=F(W),[(arc(54,54,22,155,205),A,10.5),(arc(54,54,22,-155,-45),C,10.5),(arc(54,54,22,150,50),G,10.5),(arc(54,54,22,45,0),B,10.5),('M56 54H76',B,10.5)]
    I['google_one']=F(W),[('M42 44L56 34',A,13.5),('M59 36V76',B,13.5),(c(59,34.5,6.7),G)]
    I['google_tv']=F(W),[('M32 68V40',G,8.5),('M32 38H72',B,8.5),('M76 38V66',C,8.5),('M36 68H76',A,8.5),('M44 81H64',S,5)]
    I['grok']=F(S),[(c(54,54,20),W,7),('M31 79L79 28',S,17),('M34 76L77 30',W,6)]
    I['hollandsnieuwe']=F(W),[X('h',39,51,34,V),X('n',62,56,24.5,P),(c(79,64.5,4),O)]
    I['hap_van_hier']=F(S),[(house(),A),(c(70,32,7),S),(c(79,41,7.5),S),(c(85,51,6),S),('M46 80V66A8 8 0 0 1 62 66V80Z',S),(c(46,53,3),S),(c(62,53,3),S)]
    I['hearth']=F(C2),[('M34 80V56A20 20 0 0 1 74 56V80',W,6.5),('M54 48C66 60 66 64 65 70A11 11 0 0 1 43 70C43 64 48 63 49 57Q53 59 54 48Z',A),('M54 64Q61 70 58 76A5 5 0 0 1 50 76Q49 71 54 64Z',PE)]
    I['google_home']=F(W),[('M32 54V77',A,10),('M32 77H76',B,10),('M76 77V54',G,10),('M31 52L54 32L77 52',C,10)]
    I['home_connect']=F(B),[(house(),W),(c(54,70,4),B),(arc(54,70,11,-145,-35),B,4.5),(arc(54,70,20,-140,-40),B,4.5)]
    I['hoogvliet']=F(B,('M0 76Q28 62 54 74T108 68V108H0Z',C)),[X('h',54,50,36,W)]
    I['instagram']=F(P,(c(100,4,56),V),(c(16,100,50),A)),[(rr(33,33,42,42,13),W,5.5),(c(54,54,10),W,5.5),(c(66.5,41.5,3),W)]
    I['ir_remote']=F(T),[(arc(54,38,12,-140,-40),W,4),(rr(40,38,28,80,9),S),(c(54,51,5.5),C),(c(47.5,65,3.5),W),(c(60.5,65,3.5),W),(c(47.5,76,3.5),W),(c(60.5,76,3.5),W)]
    I['jlab']=F(SK),[('M31 62V54A23 23 0 0 1 77 54V62',W,6.5),(rr(25,56,15,24,7),S),(rr(68,56,15,24,7),S)]
    I['klarna']=F(LP),[X('K',50,54,34,S),(c(75,66,5.5),S)]
    I['klm']=F(SK),[mk('klm',W,58)]
    I['lens']=F(W),[('M31 46V40Q31 31 40 31H46',C,8),('M62 31H68Q77 31 77 40V46',A,8),('M31 62V68Q31 77 40 77H46',G,8),(c(54,54,11.5),B),(c(73,73,5.5),B)]
    I['linkedin']=F(B2),[X('in',54,54,36,W)]
    I['liseberg']=F(G),[(rot(el(43,38,7,17),-8,43,54),W),(rot(el(65,38,7,17),8,65,54),W),(rot(el(43,39,3,11),-8,43,54),LP),(rot(el(65,39,3,11),8,65,54),LP),(c(54,68,21),W),(c(46,65,3.3),S),(c(62,65,3.3),S),(el(54,72,4,2.8),P),(c(41,74,3.5),LP),(c(67,74,3.5),LP)]
    I['listonic']=F(G),[('M34 26H74V80L67.3 74L60.7 80L54 74L47.3 80L40.7 74L34 80Z',W),('M41 38L44 41L49 35M41 51L44 54L49 48',G,3.5),('M55 39H67M55 52H67',S,4),('M42 64H67',L,4)]
    I['love_counter']=F(P),[(heart(54,57,2.75),W),('M54 44V55L62 60',P,4.5)]
    I['maps']=F(G,('M0 0H60L0 66Z',PE),('M0 108V84Q40 74 60 90T108 82V108Z',SK),('M-4 72L72 -4M62 -4V108',W,6)),[('M58 80C49 66 43 58 43 49A15 15 0 0 1 73 49C73 58 67 66 58 80Z',C),(c(58,49,6),W)]
    aw=[(rc(12*i,0,12.2,42),W if i%2 else O) for i in range(9)]+[(c(12*i+6,42,6),W if i%2 else O) for i in range(9)]
    I['marktplaats']=F(A,*aw),[(rc(0,72,108,36),S),('M50 51L58 58.5L50 66',S,5.5)]
    I['mcdonalds']=F(C),[('M31 77C31 23 51 23 54 68C57 23 77 23 77 77',A,8)]
    I['medgemak']=F(T),[(rot('M54 40H70A14 14 0 0 1 70 68H54Z',-45),P),(rot('M54 40H38A14 14 0 0 0 38 68H54Z',-45),W),(rot('M60 46H69',-45),LP,3.5)]
    I['meet']=F(G),[(po(62,54,82,39,82,69),A),(rr(26,37,42,34,8),W),(c(47,54,6),G)]
    I['messages']=F(B),[(rr(38,28,44,32,14),SK),('M36 66L32 80L52 70Z',W),(rr(26,42,46,32,14),W),(c(39,58,3),B),(c(49,58,3),B),(c(59,58,3),B)]
    I['messenger']=F(N),[mk('messenger',W,52)]
    I['mijn_delta']=F(B2),[X('DELTA',54,65,30,W,56),(arc(40,60,26,-85,-28),SK,4.5),(arc(40,60,17,-85,-22),SK,4.5),(arc(40,60,35,-82,-34),SK,4.5)]
    I['my_dhl']=F(A),[(tf(text('DHL',0,0,20),(1,0,-.25,1,53,50)),C2),(rc(0,66,54,4),C2),(rc(0,73,46,4),C2),(rc(60,66,48,4),C2),(rc(52,73,56,4),C2)]
    I['my_files']=F(B2,('M0 28H42L50 36H108V108H0Z',B)),[(rr(30,34,48,40,4),W),('M38 42H62',L,3.5),(rc(0,52,108,56),SK),(rr(44,68,20,5,2.5),W)]
    I['native_camera']=F(A),[(rr(42,31,24,14,4),S),(rr(24,38,60,40,8),S),(c(54,58,15),W),(c(54,58,10),SK),(c(54,58,5),S2),(c(75,46,3),C),(rr(29,34,8,6,2),C)]
    I['netflix']=F(S),[(rc(37,28,11,52),C2),(rc(60,28,11,52),C2),(po(37,28,48,28,71,80,60,80),C)]
    I['nextenergy']=F(V),[('M32 46V62',T,7.5),('M44 34V74',W,7.5),('M64 34V74',W,7.5),('M76 46V62',P,7.5),('M57 38L49 56H59L51 72',A,4)]
    I['notes']=F(O),[(rr(32,26,42,56,5),W),('M40 38H66M40 48H66M40 58H54',L,4),(rot(rc(62,42,9,30),35,66,58),A),(rot(po(62,72,71,72,66.5,80),35,66,58),S),(rot(rc(62,38,9,5),35,66,58),P)]
    I['nos']=F(W),[X('N',34,54,20,S),(c(54,54,8.7),C,5.5),X('S',74,54,21,S)]
    I['npo_start']=F(S),[(rot(rr(33,33,42,42,6),45),O),(play(53,54,1.05),W)]
    I['ns']=F(A),[mk('nederlandsespoorwegen',S,58)]
    I['opera_gx']=F(S),[(c(54,54,29),P),(el(54,54,14,22),S)]
    I['overstap']=F(N),[('M27 40H38C52 40 56 68 70 68H81',W,6.5),('M27 68H38C52 68 56 40 70 40H81',A,6.5),(c(54,54,8),N),(c(54,54,8),W,5)]
    I['ovpay']=F(P),[X('OV',48,46,22,W),X('pay',46,71,16,W),(arc(62,66,9,-40,40),W,3.5),(arc(62,66,16,-40,40),W,3.5)]
    I['pathe']=F(A),[(el(54,51,33,24),S),(po(40,68,58,72,36,86),S),X('Pathé',54,50,30,A,48)]
    I['pathe_thuis']=F(S),[(house(),A),(play(53,60,1.05),S)]
    I['paypal']=F(N),[(text('P',61,60,37),SK),(text('P',49,49,37),W)]
    I['phone']=F(G),[('M40 41Q44 65 68 69',W,10),('M38 34L41 43',W,15),('M75 71L66 68',W,15)]
    I['phone_manager']=F(T),[(shield(54,54,1.1),W),('M43 54L51 62L66 46',T2,6)]
    pet='M54 54V24A15 15 0 0 1 54 54Z'
    I['google_photos']=F(W),[(rot(pet,0),C),(rot(pet,90),B),(rot(pet,180),G),(rot(pet,270),A)]
    I['photos']=F(PE),[(c(66,44,15),O),(po(0,86,36,46,86,108,0,108),V),(po(26,108,74,58,108,90,108,108),S)]
    I['picnic']=F(C2),[mk('picnic',W,54)]
    I['pinterest']=F(P),[mk('pinterest',W,56)]
    I['play_store']=F(W),[(po(35,27,57,54,35,81),B),(po(35,27,70,46,57,54),G),(po(35,81,70,62,57,54),C),(po(57,54,70,46,85,54,70,62),A)]
    I['plum_widgets']=F(S),[(c(54,59,25),V),(arc(54,59,18,190,240),W,4),('M54 36Q55 27 62 25',M,4),('M60 34Q66 22 80 26Q76 38 60 34Z',G),(heart(54,61,1.15),LP)]
    I['podimo']=F(V),[(rr(45,28,18,32,9),W),('M36 50A18 18 0 0 0 72 50',W,5),('M54 69V79M44 80H64',W,5),(c(54,38,3.5),P)]
    I['polarsteps']=F(P),[('M14 84Q40 88 42 70T62 54T70 34',W,5),(c(42,70,5.5),A),('M70 24L88 31L70 39Z',A),('M70 24V48',W,4),(c(26,85,4),W)]
    I['postnl']=F(O),[('M28 36Q30 30 37 32L80 50Q86 54 80 59L38 78Q29 80 28 71Z',W),X('post',52,54,20,O,33)]
    I['prime_video']=F(SK),[(play(52,45,1.55),W),('M31 70Q54 84 76 71',S,5),('M67 69L77 70L74 79',S,5)]
    fi=lambda x,y:[(rr(x,y,20,20,4),W),(rr(x+5,y+5,10,10,2),C)]
    I['qr_scanner']=F(C),fi(28,28)+fi(60,28)+fi(28,60)+[(rr(60,60,8,8,2),W),(rr(72,60,8,8,2),S),(rr(60,72,8,8,2),S),(rr(72,72,8,8,2),W)]
    I['rednote']=F(P2),[mk('xiaohongshu',W,58)]
    I['rabobank']=F(N),[(c(54,54,30),O),(c(54,42,9),W),('M34 76A20 20 0 0 1 74 76A30 30 0 0 1 34 76Z',W)]
    I['rar']=F(P,(rc(0,40,108,28),G),(rc(0,68,108,40),B)),[(rc(18,32,30,3),W),(rc(18,52,30,3),W),(rc(18,79,30,3),W),(rc(58,0,14,108),A),(rr(53,45,24,18,4),W),(rr(59,50,12,8,2),A)]
    I['recorder']=F(C,(rc(0,70,108,40),S)),[(f'M{30+i*8} {48-h}V{48+h}',W,4.5) for i,h in enumerate((4,10,17,8,14,6,3))]+[(c(54,80,5),P)]
    I['rewards']=F(B),[('M36 34H30Q28 50 42 52M72 34H78Q80 50 66 52',A2,5),('M37 28H71V44A17 17 0 0 1 37 44Z',A),(rc(50,58,8,14),A2),(rr(40,71,28,9,3),W),(star(54,43,9.5,4.2),W)]
    I['settings']=F(S),[(gear(54,54,30,22),W),(c(54,54,12.5),T),(c(54,54,6),S)]
    I['shazam']=F(B),[mk('shazam',W,54)]
    I['sheets']=F(G),[(rr(30,28,48,52,6),W),(rc(30,40,48,5),G2),('M46 48V78M33 57H75M33 68H75',L,3.5)]
    I['shop']=F(V),[X('shop',54,55,30,W,58)]
    I['skyshowtime']=F(S),[X('sky',54,45,27,W),X('SHO',42,71,12,P),('M65 71H76',A,4),(play(77,71,.6),A)]
    I['sound_connect']=F(N),[(c(44,65,17),O),(play(60,45,1.65),W)]
    I['stash']=F(S,('M0 34H40L48 42H108V108H0Z',A2),(rc(0,50,108,58),A)),[(play(53,69,.95),S)]
    I['steam']=F(T3),[mk('steam',W,56)]
    I['steam_link']=F(S),pad(54,60,W,S,B)+[(arc(54,42,9,-145,-35),T,4),(arc(54,42,17,-140,-40),T,4)]
    I['teams']=F(V),[(c(73,42,7),LP),('M62 78V56Q62 52 66 52H80Q86 52 86 58V68Q86 78 74 78Z',LP),(c(56,37,9),W),('M42 80V54Q42 50 46 50H66Q70 50 70 54V68A14 14 0 0 1 56 82Z',W),(rr(24,46,29,29,5),S),X('T',38.5,60.5,15,W)]
    hexp=lambda r:po(*[v for i in range(6) for v in at(54,54,r,-90+60*i)])
    I['team_coach']=F(S),[(hexp(31),V),(po(54,54,*at(54,54,31,-90),*at(54,54,31,-30),*at(54,54,31,30),*at(54,54,31,90)),V2),(hexp(20),V),(star(54,54,14,6),A)]
    I['telegram']=F(SK),[(po(22,53,84,29,73,79,50,63),W),(po(42,58,84,29,50,63,48,76),L),(po(48,76,50,63,58,69),SL)]
    I['thuisbezorgd']=F(O),[(house(),W),('M45 47V74M40 47V54Q40 58 45 58Q50 58 50 54V47',O,3.2),('M62 74V47Q69 52 67 62H62',O,3.2)]
    I['ai_translate']=F(C),[(c(66,44,18),S),wen(66,44,W,.95),(c(43,65,20),W),X('A',43,64.5,21,C)]
    I['google_translate']=F(W),[(rr(46,42,38,38,6),L),wen(67,62,S,1.05),(po(46,72,60,72,52,82),B2),(rr(24,27,38,45,6),B),X('G',43,49.5,20,W)]
    I['tumblr']=F(S),[mk('tumblr',W,48)]
    I['twitch']=F(V),[mk('twitch',W,48)]
    I['twitchcon']=F(P,(rc(0,0,108,30),V),(rc(0,78,108,30),T)),[mk('twitch',S,42,57,57),mk('twitch',W,42)]
    I['uber']=F(S2),[X('Uber',54,54,30,W,58)]
    I['ultimea']=F(V2),[('M34 34V52A20 20 0 0 0 74 52V34',W,8),('M44 34L54 50L64 34',A,6.5)]
    I['videos']=F(P,(rc(0,0,31,108),S),(rc(77,0,31,108),S)),[(rr(20.5+x,24+i*13,7,7,2),W) for x in(0,60) for i in range(5)]+[(play(53,54,1.25),W)]
    I['wallet']=F(W,(rc(0,28,108,80),C),(rc(0,38,108,70),A),(rc(0,48,108,60),G),('M0 58H38Q44 58 46 63Q54 71 62 63Q64 58 70 58H108V108H0Z',S)),[]
    pt=lambda s,a:rot(tf('M0 0C-13 -14 -9 -30 0 -40C9 -30 13 -14 0 0Z',(s,0,0,s,54,74)),a,54,74)
    I['warframe']=F(T3),[(pt(.95,-68),T),(pt(.95,68),T),(pt(1.05,-36),L),(pt(1.05,36),L),(pt(1.18,0),W)]
    I['wawawawa']=F(T),[(c(38,50,15),W),(c(56,42,17),W),(c(72,53,14),W),(c(52,60,17),W),(po(38,64,54,72,32,84),W),(c(46,50,3.5),S),(c(64,50,3.5),S),(el(55,60,5,6.5),P)]
    I['x']=F(S2),[mk('x',W,42)]
    I['ytdlp']=F(C),[('M54 26V56M42 46L54 58L66 46',W,7.5),('M0 72H34L42 80H66L74 72H108V108H0Z',S)]
    I['yahoo_mail']=F(V),[(rc(0,46,108,62),W),(po(0,40,108,40,108,46,54,78,0,46),V2),X('y!',54,38,25,W)]
    I['youtube']=F(W),[(rr(23,33,62,42,12),C2),(play(53,54,.95),W)]
    I['yr']=F(B,(c(84,24,21),A)),[X('yr',52,58,31,W)]
    I['yt_music']=F(C),[(c(54,54,29),W),(c(54,54,18),C,4),(play(53,54,.8),C)]
    I['yt_studio']=F(S),[(hexp(31),C),(c(54,54,17),W),(play(53,54,.85),C)]
    I['zekur']=F(T2),[('M36 34H70L38 74H72',W,8.5)]
    I['mind_space']=F(V),[(c(44,38,11),W),(c(36,53,12),W),(c(44,68,11),W),(rc(42,28,12,51),W),(c(64,38,11),LP),(c(72,53,12),LP),(c(64,68,11),LP),(rc(54,28,12,51),LP),(star4(54,54,17),S)]

    FIRST=dict(I)  # the original drawings, before any were swapped for real logos
    # Real logos, recoloured. These replace the earlier reinterpretations.
    q=lambda r0,r1,a:(lambda p,u,v,w:f'M{n(p[0])} {n(p[1])}A{r1} {r1} 0 0 1 {n(u[0])} {n(u[1])}L{n(v[0])} {n(v[1])}A{r0} {r0} 0 0 0 {n(w[0])} {n(w[1])}Z')(at(54,54,r1,a),at(54,54,r1,a+90),at(54,54,r0,a+90),at(54,54,r0,a))
    I['authy']=F(C),tr('authy',(W,'#FFCFD0'),46)
    I['disney_plus']=F(B2),tr('disney_plus',(W,),65,line=.25)
    I['chatgpt']=F(T3),[mk('openai',W,48)]
    I['alexa']=F(B),tr('alexa',(W,),54)
    I['amazon']=F(A,(rc(40,0,28,38),SK)),tr('amazon',(S,),58,y=59)
    I['teletekst']=F(S2),tr('teletekst',(W,C),56)
    I['albert_heijn']=F(W),tr('albert_heijn',(B,),56)
    I['bol']=F(N),tr('bol',(W,),58)
    I['capcut']=F(W),tr('capcut',(S,),50)
    I['comfylink']=F(S2),tr('comfylink+comfylink2',(W,SK),54)
    I['crayon']=F(V),[('M28 108V54A26 26 0 0 1 80 54V108Z',S),('M34 108V54A20 20 0 0 1 74 54V108Z',A),(c(46,54,3.6),S),(c(62,54,3.6),S),('M48 62H60A6 6 0 0 1 48 62Z',S),('M51 66Q54 63.5 57 66A6 6 0 0 1 51 66Z',P)]
    I['digid']=F(S),tr('digid',(W,O),58)
    I['eneco']=F(W),[*tr('eneco',(P2,),36,66,54),(c(38,59,11.5),C),(c(50,53,6.5),A),(c(37,39,5.5),O),(c(46,28,4),C),(c(55,77,6),P)]
    I['eventim']=F(S),tr('eventim',(A,),60)
    I['filmstaden']=F(C2),tr('filmstaden',(W,),52)
    I['find_hub']=F(W),[(q(17,29,-90),C),(q(17,29,90),A),(q(9,17.5,180),N),(q(9,17.5,-90),B),(q(9,17.5,0),G),(q(9,17.5,90),G2)]
    I['flightradar24']=F(B2),tr('flightradar24',(W,),56)
    I['grok']=F(S2),tr('grok',(W,),58)
    I['hollandsnieuwe']=F(W),tr('hollandsnieuwe',(S,O,P,V),61)
    I['hap_van_hier']=F(N),[(house(),A),(c(70,32,7),N),(c(79,41,7.5),N),(c(85,51,6),N),('M46 80V66A8 8 0 0 1 62 66V80Z',N)]
    I['hearth']=F(C2),[('M35 78V55A19 19 0 0 1 73 55V78',W,7.5),(c(54,65,7),W)]
    I['home_connect']=F(B),tr('home_connect',(W,),50)
    I['hoogvliet']=F(W),tr('hoogvliet',(B,C),60)
    I['jlab']=F(SK),tr('jlab',(W,),56)
    I['klarna']=F(LP),tr('klarna',(S2,),46)
    I['liseberg']=F('#FFE3EA'),tr('liseberg',('#4A9A72',),62,line=.6)
    I['love_counter']=F(C),[(heart(54,55,2.5),W)]
    I['marktplaats']=F(A),tr('marktplaats',(S,),44)
    I['medgemak']=F(W),tr('medgemak',(T,P),56)
    I['mijn_delta']=F(B2),tr('mijn_delta',(W,),62)
    I['my_dhl']=F(A),[(d:=mk('dhl',C2,68)),(d[0],C2,.5)]
    I['native_camera']=F(W),[(rr(42,29,24,16,5),S),(rr(23,37,62,43,8),S),(c(54,58,17),S2),(c(54,58,13),B),(c(54,58,7),S2),(c(49,53,3),W),(c(77,45,3),L)]
    I['nextenergy']=F(V2),tr('nextenergy',(T,O,W,A),44)
    I['nos']=F(W),tr('nos',(SL,C),56)
    I['npo_start']=F(S),[(tf('M0 -33L33 0L0 33L-33 0Z',(.88,0,0,.88,54,54)),O),(tf('M0 -33L33 0L0 33L-33 0Z',(.88,0,0,.88,54,54)),O,6),*tr('npo_start',(W,),44)]
    I['opera_gx']=F(S2),tr('opera_gx',(P,),52,line=.6)
    I['ovpay']=F(P),tr('ovpay',(W,),54)
    I['pathe']=F(A),tr('pathe',(W,S2),58)
    I['pathe_thuis']=F(A),tr('pathe_thuis',(W,S2),48)
    I['paypal']=F(N),tr('paypal',('#C3D0FF',W),50)
    I['plum_widgets']=F(S2),[(heart(54,55,2.2),LP)]
    I['podimo']=F(V2),tr('podimo',(W,),48)
    I['polarsteps']=F(P),tr('polarsteps',(W,),54)
    I['postnl']=F(O),tr('postnl',(W,),54,line=.5)
    I['prime_video']=F(B),tr('prime_video',(W,),50)
    I['rabobank']=F(N),tr('rabobank',(W,),62,line=.7)
    I['sheets']=F(W),[(rr(66,36,20,37,6),G2),(rr(23,32,56,45,8),G),('M39 41V64M31 47H60',W,5)]
    I['shop']=F(V2),tr('shop',(W,),60)
    I['skyshowtime']=F(V2),tr('skyshowtime',(W,),62)
    I['thuisbezorgd']=F(O),tr('thuisbezorgd',(W,),54)
    I['uber']=F(S2),tr('uber',(W,),58)
    I['ultimea']=F(V2),tr('ultimea',(W,),48)
    I['warframe']=F(W),tr('warframe',(B2,),62)
    I['yahoo_mail']=F(V2),tr('yahoo_mail',(W,),52)
    I['yr']=F(SK),tr('yr',(W,),52)
    I['zekur']=F(W),tr('zekur',(S,),62)
    I['berichtenbox']=F(O),[(rot(rr(25,46,58,40,5),-12,54,66),W),(rot('M27 49L54 70L81 49',-12,54,66),L,4.5),(rc(43,0,22,44),B2),(star(54,31,6.5,2.8),W)]
    jz=lambda d:tf(d,(1.15,0,0,1.15,-8.1,-5.8))
    I['balatro']=F(S),[(jz(d),k) for d,k in [
        ('M46 47C43 41 42 37 40 37C37 37 37 41 37 45C33 38 36 31 42 32C47 33 50 38 52 47Z',A),
        ('M63 47C66 41 67 37 69 37C72 37 72 41 72 45C76 38 73 31 67 32C62 33 59 38 57 47Z',A),
        (c(37,46,2.9),W),(c(72,46,2.9),W),
        ('M54.5 61L63 59Q73 61 76 73L69 71L65 79L58.5 73L54.5 78L50.5 73L44 79L40 71L33 73Q36 61 46 59Z',SK),
        ('M54.5 61L59 60L58.5 73L54.5 78L50.5 73L50 60Z',B),
        (c(33.5,74,2.7),C),(c(44,79.5,2.7),W),(c(65,79.5,2.7),W),(c(75.5,74,2.7),C),
        (el(54.5,53,10.5,11),W),
        ('M42.5 51C43 38 47 25 56 23C61 22 64 25 63.5 29C61 27.5 60 29 61 32C64 38 66 45 66.5 51Q54.5 42 42.5 51Z',C),
        (c(63.5,30,3),W),(el(50.3,51.5,1.9,1.7),S),(el(58.7,51.5,1.9,1.7),S),(c(54.5,54.5,1.5),C),
        ('M47.5 56Q54.5 59 61.5 56Q60 62.5 54.5 62.5Q49 62.5 47.5 56Z',C2)]]
    I['aliexpress']=F(W),[(rr(29,27,50,46,13),A2),(rr(29,32.5,50,48,13),C),('M40 44A14 14 0 0 0 68 44',W,5),(c(40,43,4),C2),(c(68,43,4),C2),('M40 43V45M68 43V45',W,5)]
    I['listonic']=F(G),[('M29 28H69V82H39Q29 82 29 71Z',W),*[(c(x,28,3),G) for x in(34,44,54,64)],
        ('M39 82Q51 82 51 72V71Q51 69 53 69H82Q84 69 84 71Q84 82 73 82Z','#BFE6CF'),
        ('M37.5 42H60M37.5 51H60M37.5 60H60',G2,4.6),
        (po(71,25,83,37,112,8,100,-4),A),(po(77,31,83,37,112,8,106,2),A2),(po(71,25,83,37,64.5,43.5),PE),(po(67,35.7,72.3,41,64.5,43.5),S)]
    lobes=[at(56,51,18.5,a) for a in range(0,360,45)]
    I['wawawawa']=F(T),[*[(c(x,y,11.5),W) for x,y in lobes],(c(56,51,20),W),*[(c(x,y,8),T) for x,y in lobes],(c(56,51,20.5),T),
        ('M46 50H68L69 60Q69 67 62 67H52Q45 67 45 60Z',T3),
        ('M43 45Q43 39 50 39Q53 34 60 37Q71 37 71 45V52A2.6 2.6 0 0 1 65.8 52V50A2.4 2.4 0 0 0 61 50V57A2.7 2.7 0 0 1 55.6 57V51A2.3 2.3 0 0 0 51 51V54A2.6 2.6 0 0 1 45.8 54V50Q43 49 43 45Z',W),
        (c(35,77,4.2),W),(c(29,82.5,2.4),W)]
    # Fuller, softer versions of the logos that still looked thin or hard-edged.
    I['mijn_delta']=F(B2),tr('mijn_delta',(W,),65,line=.6)
    I['home_connect']=F(B),tr('home_connect',(W,),56)
    I['wallet']=F(W),[(rr(24,27,60,40,10),G),(rr(24,35,60,40,10),A),(rr(24,43,60,38,10),C),('M24 52Q32 50 40 54Q54 62 68 54Q76 50 84 52V73A10 10 0 0 1 74 83H34A10 10 0 0 1 24 73Z',B)]
    I['warframe']=F(W),tr('warframe',(B2,),64,line=1.3)
    I['ovpay']=F(P),tr('ovpay',(W,),56,line=1.2)
    I['eneco']=F(W),[(soft('M55 35H83L80 45H67V49.5H79V58.5H67V63H82V73H55Z',1.9),P2),(c(37,61,12),C),(c(51.5,53,9.6),W),(c(51.5,53,7.8),A),(c(36,40,5.2),N),(c(46.5,29,4.2),C),(c(56,80,6),P)]
    lobes=[at(55,51,19,a) for a in range(0,360,45)]
    I['wawawawa']=F(T),[*[(c(x,y,12),W) for x,y in lobes],(c(55,51,20),W),*[(c(x,y,8.4),T) for x,y in lobes],(c(55,51,21),T),
        *[(tf(d,(.86,0,0,.86,7.7,7.6)),*k) for d,*k in [
        ('M42 52H68L68.5 62Q68.5 69 62 69H48Q41.5 69 41.5 62Z',T3),
        ('M39 45Q38 38 46 37Q50 31 58 35Q71 34 71.5 45V53A3 3 0 0 1 65.5 53V51A2.6 2.6 0 0 0 60.3 51V58.5A3 3 0 0 1 54.3 58.5V52A2.4 2.4 0 0 0 49.5 52V55A2.9 2.9 0 0 1 43.7 55V51Q39 50 39 45Z',W)]],
        (c(33.5,79,4.2),W),(c(27.5,83,2.3),W)]
    sq=mk('picnic',W,54)[0]; I['picnic']=F(C2),[(rr(27,27,54,54,7),W),('M'+'M'.join(sq.split('M')[2:]),C2)]
    I['phone']=F(G),[((h:=tf('M6.62 10.79C8.06 13.62 10.38 15.93 13.21 17.38L15.41 15.18C15.68 14.91 16.08 14.82 16.43 14.94C17.55 15.31 18.76 15.51 20 15.51C20.55 15.51 21 15.96 21 16.51V20C21 20.55 20.55 21 20 21C10.61 21 3 13.39 3 4C3 3.45 3.45 3 4 3H7.5C8.05 3 8.5 3.45 8.5 4C8.5 5.25 8.7 6.45 9.07 7.57C9.18 7.92 9.1 8.31 8.82 8.59Z',(2.35,0,0,2.35,25.8,25.8))),W),(h,W,3.4)]
    LIKED='''alexa teletekst rabobank jlab flightradar24 liseberg polarsteps podimo prime_video pathe_thuis hap_van_hier hearth comfylink crayon love_counter marktplaats native_camera plum_widgets sheets find_hub hoogvliet my_dhl yahoo_mail zekur hollandsnieuwe'''.split()
    for k in LIKED: I[k]=FIRST[k]
    # Redrawn to STYLE.md: the tile is the thing, big flat blocks, chunky round shapes.
    I['amazon']=FIRST['amazon']
    call=lambda k,x,y:tf('M6.62 10.79C8.06 13.62 10.38 15.93 13.21 17.38L15.41 15.18C15.68 14.91 16.08 14.82 16.43 14.94C17.55 15.31 18.76 15.51 20 15.51C20.55 15.51 21 15.96 21 16.51V20C21 20.55 20.55 21 20 21C10.61 21 3 13.39 3 4C3 3.45 3.45 3 4 3H7.5C8.05 3 8.5 3.45 8.5 4C8.5 5.25 8.7 6.45 9.07 7.57C9.18 7.92 9.1 8.31 8.82 8.59Z',(k,0,0,k,x-12*k,y-12*k))
    I['whatsapp']=F(G),[(po(33,60,47,76,29,81),W),(po(33,60,47,76,29,81),W,5),(c(56,52,27),W),(call(1.35,56,52),G),(call(1.35,56,52),G,4)]
    quad=((po(0,0,54,54,108,0),C),(po(108,0,54,54,108,108),B),(po(108,108,54,54,0,108),G),(po(0,108,54,54,0,0),A))
    I['google']=F(W,*quad),[(arc(54,54,21,-42,-360),W,12),('M56 54H75',W,12)]
    t3=lambda a:at(54,54,18,a)
    far=lambda a:(at(54,54,18,a)[0]+110*math.cos(math.radians(a+90)),at(54,54,18,a)[1]+110*math.sin(math.radians(a+90)))
    I['chrome']=F(C,(po(*t3(30),*far(30),-60,150,-60,20,*t3(150)),G),(po(*t3(30),*far(30),60,170,170,170,170,36,*t3(-90)),A)),[(c(54,54,23),W),(c(54,54,15),B)]
    I['gmail']=F(W,(po(0,0,108,0,108,18,54,64,0,18),C2),(po(0,17,34,40,34,108,0,108),B),(po(108,17,74,40,74,108,108,108),G)),[('M4 19.5L54 60L104 19.5',C,17)]
    I['calendar']=F(W,(rc(0,0,108,42),B)),[(rr(36,18,7,16,3.5),W),(rr(65,18,7,16,3.5),W),X('14',52,65,27,S),(po(108,50,108,108,50,108),A)]
    tri=lambda x,y,q:po(x,y-q,x+q*.92,y+q*.62,x-q*.92,y+q*.62)
    I['drive']=F(B,(po(54,0,54,58,0,90,0,0),G),(po(54,0,54,58,108,90,108,0),A)),[(tri(54,57,27),W,12)]
    I['maps']=F(G,(po(0,0,46,0,0,46),A),(c(8,104,40),B)),[('M-4 62L62 -4M30 112L112 44',W,10),('M54 82C44 68 34 59 34 46A20 20 0 0 1 74 46C74 59 64 68 54 82Z',C),(c(54,46,8),W)]
    hd=lambda x,y,q,a:f'M{n(at(x,y,q,a)[0])} {n(at(x,y,q,a)[1])}A{q} {q} 0 0 1 {n(at(x,y,q,a+180)[0])} {n(at(x,y,q,a+180)[1])}Z'
    I['google_photos']=F(S),[(hd(54,37,17,-90),C),(hd(71,54,17,0),B),(hd(54,71,17,90),G),(hd(37,54,17,180),A)]
    I['find_hub']=F(W,(rc(0,0,54,54),B),(rc(54,0,54,54),C),(rc(54,54,54,54),G),(rc(0,54,54,54),A)),[(c(54,54,26),W),(c(54,54,17),S),(c(54,54,7),W)]
    I['gemini']=F(N,(po(0,0,72,0,0,72),LP),(po(72,0,108,0,108,22,22,108,0,108,0,72),V)),[(star4(51,56,31),W),(star4(51,56,31),W,5),(star4(78,30,7),W),(star4(78,30,7),W,2.5)]
    I['google_one']=F(B,(rc(0,76,108,32),G)),[('M58 34L40 46',A,15),('M60 34V76',W,15)]
    scr=rr(24,28,60,44,11)
    I['google_tv']=F(S),[(cut(rc(0,0,54,50),scr),B),(cut(rc(54,0,54,50),scr),C),(cut(rc(54,50,54,54),scr),A),(cut(rc(0,50,54,54),scr),G),(play(52,50,1.05),W),(play(52,50,1.05),W,4),('M42 81H66',W,6)]
    I['google_home']=F(SK,(rc(0,84,108,24),G)),[(po(54,28,84,54,84,84,24,84,24,54),W),('M20 54L54 27L88 54',C,12),('M45 84V71A9 9 0 0 1 63 71V84Z',A)]
    I['lens']=F(B),[('M30 46V40A10 10 0 0 1 40 30H46M62 30H68A10 10 0 0 1 78 40V46M30 62V68A10 10 0 0 0 40 78H46',W,8.5),(c(54,54,11.5),W),(c(73,73,7),A)]
    I['assistant']=F(S),[(c(40,42,25),B),(c(76,52,12.5),C),(c(66,77,11),A),(c(79,30,6),G)]
    I['meet']=F(G),[(po(66,54,86,40,86,68),A),(po(66,54,86,40,86,68),A,6),(rr(-12,34,78,40,11),W),(c(48,54,7),C)]
    I['messages']=F(B),[(po(28,60,46,70,27,82),W),(po(28,60,46,70,27,82),W,5),(rr(23,29,62,43,19),W),(c(39,50.5,5),C),(c(54,50.5,5),A),(c(69,50.5,5),G)]
    ps=po(30,20,92,54,30,88)
    I['play_store']=F(S),[(cut(po(0,-10,60,54,0,118),ps,6),B),(cut(po(0,-10,120,-10,76,36,60,54),ps,6),G),(cut(po(0,118,120,118,76,72,60,54),ps,6),C),(cut(po(60,54,78,34,120,34,120,74,78,74),ps,6),A)]
    I['google_translate']=F(B,(po(72,0,108,0,108,108,36,108),W)),[X('G',38,43,27,W),wen(72,68,S,1.35)[:2]+(6,)]
    I['wallet']=F(G,(rc(0,33,108,75),A),(rc(0,45,108,63),C),('M0 57Q18 54 32 60Q54 72 76 60Q90 54 108 57V108H0Z',B)),[(rr(62,66,60,13,6.5),W)]
    I['docs']=F(B),[(rr(28,25,52,100,8),W),('M60 23H83V46Z',B),('M62 25V37A6 6 0 0 0 68 43H80Z',SK),('M40 54H68M40 67H68M40 80H58',B,6)]
    I['sheets']=F(G,(rc(0,0,108,38),G2)),[('M-4 38H112M-4 64H112M46 38V112',W,6),(rr(55,73,40,40,3),PE)]
    I['files']=F(A,(rc(0,0,108,30),C)),[(rr(30,26,48,50,7),W),('M40 38H62',L,5),('M0 50H40Q46 50 49 54T58 58H108V108H0Z',B),(rr(44,72,20,7,3.5),W)]
    I['youtube']=F(C),[(rr(23,33,62,42,14),W),(play(52.5,54,1),C),(play(52.5,54,1),C,4)]
    I['yt_music']=F(C),[(c(54,54,30),S),(arc(54,54,22,-70,-20),SL,4.5),(arc(54,54,22,110,160),SL,4.5),(c(54,54,14.5),W),(play(53,54,.6),C),(play(53,54,.6),C,3)]
    I['yt_studio']=F(S),[(soft(gear(54,54,32,25,8),2),C),(c(54,54,16),W),(play(53,54,.65),C),(play(53,54,.65),C,3)]
    I['pack_icon']=F(LP),[(tf(d,(.86,0,0,.86,7.6,11)),*k) for d,*k in [(soft(po(31,60,77,60,54,104),3),A),('M42 66L62 88M66 66L46 88',A2,5),(c(54,46,24),C),*[(rr(x,46,w,h,w/2),C) for x,w,h in((30,14,22),(43,13,27),(56,11,20),(66,12,24))],(c(64,23,6.5),P),(c(46,46,3.6),S),(c(62,46,3.6),S),('M48 53Q54 60 60 53',S,4)]]
    # Room to breathe: the main shape spans about two thirds of the visible tile (STYLE.md, rule 3).
    def small(k,f,y=0):
        b,g=I[k]; m=(f,0,0,f,54-54*f,54-54*f+y); I[k]=b,[(tf(x[0],m),x[1],*(w*f for w in x[2:])) for x in g]
    for k,f,y in (('google',.84,0),('chrome',.86,0),('drive',.8,0),('google_photos',.8,0),('find_hub',.86,0),('gemini',.76,0),('google_one',.8,0),('google_tv',.84,0),
        ('lens',.84,0),('messages',.8,1),('play_store',.76,0),('youtube',.84,0),('yt_music',.86,0),('yt_studio',.84,0),('whatsapp',.84,0),('maps',1,0)): small(k,f,y)
    I['google_one']=F(B),I['google_one'][1]
    I['meet']=F(G),[(po(68,54,82,44,82,64),A),(po(68,54,82,44,82,64),A,5),(rr(25,37,41,34,9),W),(c(45.5,54,6),C)]
    I['assistant']=F(S),[(c(43,45,17),B),(c(71,53,9.5),C),(c(62,73,8),A),(c(74,34,4.8),G)]
    I['maps']=F(G,(po(0,0,42,0,0,42),A),(c(10,104,34),B)),[('M-4 58L58 -4M34 112L112 50',W,8),('M54 79C46 67 38 60 38 48A16 16 0 0 1 70 48C70 60 62 67 54 79Z',C),(c(54,48,6.3),W)]
    I['google_translate']=F(B,(po(70,0,108,0,108,108,38,108),W)),[X('G',40,45,21,W),wen(69,66,S,1.05)[:2]+(4.8,)]
    I['google_home']=F(SK,(rc(0,80,108,28),G)),[(po(54,34,76,54,76,80,32,80,32,54),W),('M29 54L54 32L79 54',C,9.5),('M47.5 80V70A6.5 6.5 0 0 1 60.5 70V80Z',A)]
    I['docs']=F(B),[(rr(33,27,42,54,7),W),('M60 25H77V44Z',B),('M60.5 27V37A5 5 0 0 0 65.500 42H75Z',SK),('M43 53H65M43 62H65M43 71H57',B,4.8)]
    # Speech bubbles are one smooth shape: no wedge-shaped tails.
    def bubble(x,y,r,reach,half,tipr=1.8,blend=7):
        "A round bubble and its tail as one outline, with the joins blended."
        from shapely.geometry import Point,Polygon
        g=Point(x,y).buffer(r,quad_segs=64).union(Polygon([at(x,y,r-3,135-half),at(x,y,reach,135),at(x,y,r-3,135+half)]).buffer(-.01))
        g=g.buffer(blend,quad_segs=48).buffer(-blend,quad_segs=48).buffer(-tipr,quad_segs=48).buffer(tipr,quad_segs=48).simplify(.012)
        return 'M'+'L'.join(f'{n(a)} {n(b)}' for a,b in list(g.exterior.coords)[:-1])+'Z'
    I['whatsapp']=F(G),[(bubble(55,53,24.5,36.5,21),W),(call(1.2,55,53),G),(call(1.2,55,53),G,3.4)]
    I['messages']=F(B),[('M44 35H64A15 15 0 0 1 79 50V58A15 15 0 0 1 64 73H33A4 4 0 0 1 29 69V50A15 15 0 0 1 44 35Z',W),(c(42,54,4),C),(c(54,54,4),A),(c(66,54,4),G)]
    I['community']=F(C),[('M44 33H64A15 15 0 0 1 79 48V69A4 4 0 0 1 75 73H44A15 15 0 0 1 29 58V48A15 15 0 0 1 44 33Z',W),X('1+',54,53,20,C)]
    # Approved ideas: real outline, solid colour blocks.
    I['paypal']=F(N),[(soft(q,1.8),k) for q,k in tr('paypal',(SK,W),46)]
    I['netflix']=F(S),[(soft(rc(38,30,11,48),1.8),C2),(soft(rc(59,30,11,48),1.8),C2),(soft(po(38,30,49,30,70,78,59,78),1.8),C)]
    _q=tr('postnl',(W,),51)[0][0]; _b=lambda d:(lambda b:(parse_path(d,b),b.bounds)[1])(BoundsPen(None))
    _p=sorted(('M'+z for z in _q.split('M')[1:]),key=lambda z:-(_b(z)[2]-_b(z)[0])*(_b(z)[3]-_b(z)[1])); _i=''.join(_p[2:])
    I['postnl']=F(O),[(_p[0],W),(_i,O),(_i,O,.35)]
    _q=tr('disney_plus',(W,),60,y=56)[0][0]; _p=sorted(('M'+z for z in _q.split('M')[1:]),key=lambda z:-(_b(z)[2]-_b(z)[0])*(_b(z)[3]-_b(z)[1]))
    _a=min(_p[:4],key=lambda z:_b(z)[1]); _w=''.join(z for z in _p if z!=_a); _a=tf(_a,(1,0,0,1,-.8,-2.6))
    I['disney_plus']=F(B2),[(_w,W),(_w,W,.5),(_a,SK),(_a,SK,2)]
    _m=soft(mk('tiktok',W,46)[0],1.3)
    I['tiktok']=F(S),[(tf(_m,(1,0,0,1,dx,dy)),k) for dx,dy,k in((-1.9,-1.5,T),(1.9,1.5,P),(0,0,W))]
    def steam():
        "Steam's disc with the arm cut out of it, simplified: fewer rings, thicker joints."
        from shapely.geometry import Point,LineString
        big,lil=(63.5,46),(46.5,63); P=lambda p,r:Point(p).buffer(r,quad_segs=48)
        arm=P(big,10.8).union(P(lil,8.4)).union(LineString([big,lil]).buffer(5.6)).union(LineString([(20,52.3),lil]).buffer(5.2))
        arm=arm.buffer(2.5,quad_segs=32).buffer(-2.5,quad_segs=32)
        g=P((54,54),25.5).difference(arm); g=g.buffer(-.8,quad_segs=24).buffer(.8,quad_segs=24)
        g=g.union(P(big,6.2)).union(P(lil,4)).simplify(.012); out=''
        for p in getattr(g,'geoms',[g]):
            for r in(p.exterior,*p.interiors): out+='M'+'L'.join(f'{n(a)} {n(b)}' for a,b in list(r.coords)[:-1])+'Z'
        return out
    I['steam']=F(T3,('M-4 58Q40 56 62 112H-4Z',T),('M50 -4Q58 44 112 52V-4Z',B2)),[(steam(),W)]
    # Approved ideas.
    I['uber']=F(S2),[X('Uber',54,54,21,W,50)]
    I['klm']=F(SK),[X('KLM',54,65,16,W,48),(rr(41,47.5,26,4.6,2.3),W),*[(c(x,41,3.7),W) for x in(42.6,50.2,57.8,65.4)],('M54 30V36M51 33H57',W,3)]
    _q=tr('albert_heijn',(W,),50)[0][0]; _p=sorted(('M'+z for z in _q.split('M')[1:]),key=lambda z:-(_b(z)[2]-_b(z)[0])*(_b(z)[3]-_b(z)[1])); _i=''.join(_p[1:])
    I['albert_heijn']=F(SK),[(soft(_p[0],2.5),W),(_i,B2),(_i,B2,.5)]
    # Asked for by name, drawn over the real logos.
    I['reddit']=F(O),[(el(54,60.500,22,16.6),W),(c(35.2,53.4,7.5),W),(c(72.8,53.4,7.5),W),('M54 46V43.500Q54 36.200 61 36.200H64',W,3.4),(c(66,36.2,5.6),W),
        (el(43.6,58.3,4.1,4.7),O),(el(64.4,58.3,4.1,4.7),O),('M46.500 65.500H61.500A7.500 7 0 0 1 46.500 65.500Z',O),('M46.500 65.500H61.500A7.500 7 0 0 1 46.500 65.500Z',O,1.5)]
    I['gmail']=F(S),[(soft(rc(29.5,40,10.5,35),2),B),(soft(rc(68,40,10.5,35),2),G),('M34.750 40.500L54 55.500L73.250 40.500',C,10.5)]
    _d=re.search(r' d="([^"]+)"',(MARKS/'dhl.svg').read_text())[1]; _z=SVGPathPen(None,ntos=n5); parse_path(_d,_z); _z=['M'+q for q in _z.getCommands().split('M')[1:]]
    _l=tf(''.join(_z[:4]+_z[5:8]),(3.05,0,0,3.9,54-12*3.05,54-12*3.9))
    I['my_dhl']=F(A,(rc(0,56.200,26,1.9),C2),(rc(0,59.500,24.5,1.9),C2),(rc(82.5,56.200,30,1.9),C2),(rc(81,59.500,30,1.9),C2)),[(_l,C2),(_l,C2,.5)]
    I['mijn_delta']=F(B2),[('M24.500 67C24.500 54 29 44.500 36.500 37',SK,5),('M33 67C33 57.500 36.500 50.500 42.500 44.500',SK,5),('M41.500 67C41.500 61.500 43.500 56.500 48 52',SK,5),X('DELTA',67.5,63.3,12,W,39)]
    small('mijn_delta',.9,1)
    I['steam']=F(T3,('M-4 58Q40 56 62 112H-4Z',T),('M50 -4Q58 44 112 52V-4Z',B2)),[(_t:=mk('steam',W,51)),(_t[0],W,.5)]
    SOFT=dict(capcut=1.5,klarna=2.2,ultimea=1.9,home_connect=1.3,deviantart=1.6,twitch=1.3,twitchcon=1.2,epic_games=.7,eventim=.8,grok=.9,picnic=.7,tumblr=1.4,filmstaden=1.2,digid=.6,thuisbezorgd=.9,npo_start=.7,ns=1,telegram=1.8,team_coach=2,bol=.9,bitwarden=1.6,phone_manager=1.6,skyshowtime=.5,x=.6,rednote=.5,brave=.6,prime_video=1.8,pathe_thuis=1.8,hap_van_hier=1.8,polarsteps=1,crayon=1.8,podimo=.5)
    for k,r in SOFT.items():
        b,f=I[k]; I[k]=b,[(soft(x[0],r),*x[1:]) if len(x)==2 and 'A' not in x[0] else x for x in f]
    return {k:([x for x in v[0]],[x for x in v[1]]) for k,v in I.items()}
