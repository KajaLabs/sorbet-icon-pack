# Turns openly licensed drawings into Sorbet-style icons for thousands of apps that have no drawn icon.
#   Lawnicons (Apache 2.0): line drawings and app names.   Simple Icons (CC0): real brand marks.
# Closed outlines become solid white shapes, lines inside them take the tile colour, everything else becomes a bold white line.
import re,json,math,colorsys,hashlib,sys
from pathlib import Path
from svgelements import SVG,Path as SP,Shape,Move,Close,Line,CubicBezier,QuadraticBezier,Arc,Matrix
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from shapely.prepared import prep
W,S='#F8FAFC','#626D99'
TILES={'coral':'#FF797C','pink':'#FF518E','light_pink':'#FFB3D1','orange':'#FF9B6E','amber':'#FFC689','green':'#75C597','mint':'#31CFCC','teal':'#31A0AC','sky':'#5EC9FF','blue':'#33ACF0','periwinkle':'#6C8CF5','lavender':'#9D88E8','purple':'#8670D4','slate':S,'deep_slate':'#454C73'}
n=lambda v:('%.2f'%v).rstrip('0').rstrip('.') or '0'
def tile_for(hexa):
    r,g,b=(int(hexa[i:i+2],16)/255 for i in(0,2,4)); h,s,v=colorsys.rgb_to_hsv(r,g,b); h*=360
    if s<.18 or v<.22: return 'deep_slate' if v<.25 else 'slate'
    for lim,t in((12,'coral'),(33,'orange'),(62,'amber'),(158,'green'),(178,'mint'),(192,'teal'),(204,'blue'),(216,'blue'),(238,'periwinkle'),(262,'purple'),(290,'lavender'),(345,'pink'),(361,'coral')):
        if h<=lim: return t
WORDS=[('green','garden plant tree farm eco nature golf hike health fit run sport money cash budget finance recycl grocer'),('blue','weather cloud sky air flight water sea ship travel mail mobil web browser drive file'),('coral','video movie film tv recipe cook food pizza burger fire radio news youtube'),('orange','coffee cafe delivery box parcel shop store order bike'),('pink','music love date dating beauty baby heart photo'),('purple','game play puzzle chess dream sleep meditat anime manga comic'),('periwinkle','chat messag social talk call meet translate dictionary learn school edu bank'),('teal','med doctor clinic hospital pharma insur calcul tool scan'),('slate','settings system terminal code dev launcher security lock vpn password auth camera clock')]
def tile_by_name(name,key):
    low=name.lower()
    for t,ws in WORDS:
        if any(w in low for w in ws.split()): return t
    pick=['coral','orange','green','mint','teal','sky','blue','periwinkle','lavender','purple','pink','slate']
    return pick[int(hashlib.md5(key.encode()).hexdigest(),16)%len(pick)]
def d_of(segs):
    o=''
    for s in segs:
        p=lambda q:f'{n(q.x)} {n(q.y)}'
        if isinstance(s,Move): o+='M'+p(s.end)
        elif isinstance(s,Close): o+='Z'
        elif isinstance(s,Line): o+='L'+p(s.end)
        elif isinstance(s,CubicBezier): o+=f'C{p(s.control1)} {p(s.control2)} {p(s.end)}'
        elif isinstance(s,QuadraticBezier): o+=f'Q{p(s.control)} {p(s.end)}'
    return o
def sample(segs):
    pts=[]
    for s in segs:
        if isinstance(s,Move): pts.append((s.end.x,s.end.y))
        elif isinstance(s,(Line,Close)):
            if s.end is not None: pts.append((s.end.x,s.end.y))
        else: pts+=[(q.x,q.y) for q in (s.point(i/10) for i in range(1,11))]
    return pts
def lines(g):
    out=''
    for l in getattr(g,'geoms',[g]):
        if l.geom_type=='LineString' and l.length>.6: out+='M'+'L'.join(f'{n(x)} {n(y)}' for x,y in l.simplify(.06).coords)
    return out
BOLD=1.32
def from_lines(svg,tile):
    "A line drawing -> list of (path, colour[, stroke])."
    subs=[]
    for e in SVG.parse(svg,reify=True).elements():
        if not isinstance(e,Shape): continue
        sw=float(e.stroke_width or 0) if e.stroke is not None and e.stroke.value is not None else 0
        filled=e.fill is not None and e.fill.value is not None
        p=SP(e); p.approximate_arcs_with_cubics()
        for q in p.as_subpaths():
            segs=list(SP(q)); pts=sample(segs)
            if pts: subs.append([segs,sw,filled,pts])
    if not subs: return None
    xs=[x-s[1]/2 for s in subs for x,_ in s[3]]+[x+s[1]/2 for s in subs for x,_ in s[3]]; ys=[y-s[1]/2 for s in subs for _,y in s[3]]+[y+s[1]/2 for s in subs for _,y in s[3]]
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys); w,h=x1-x0,y1-y0
    if max(w,h)<8: return None
    k=min(51/max(w,h),.36); m=Matrix(f'translate({54-k*(x0+x1)/2},{54-k*(y0+y1)/2}) scale({k})')
    items=[]
    for segs,sw,filled,_ in subs:
        q=SP(*segs)*m; q.reify(); segs=list(q); pts=sample(segs); sw=max(sw*k*BOLD,3.2 if sw else 0)
        closed=len(pts)>3 and (any(isinstance(s,Close) for s in segs) or math.dist(pts[0],pts[-1])<.4)
        poly=None
        if closed:
            poly=Polygon(pts)
            if not poly.is_valid or poly.area<1: poly=None
        items.append(dict(d=d_of(segs),sw=sw,fill=filled,poly=poly,line=LineString(pts) if len(pts)>1 else None,pts=pts))
    total=(w*k)*(h*k); ink=S if tile in('amber','light_pink') else W; T=TILES[tile]
    big=sorted([i for i in items if i['poly'] is not None and not i['fill'] and i['poly'].area>.05*total],key=lambda i:-i['poly'].area)
    top=[]; ok=True
    for i in big:
        inside=False
        for t in top:
            if t['poly'].buffer(.5).contains(i['poly']): inside=True; break
            if t['poly'].buffer(-.6).intersects(i['poly'].buffer(-.6)): ok=False
        if not inside: top.append(i)
    if not ok: top=[]
    rest=[i for i in items if not any(i is t for t in top)]
    # A lone empty circle is a ring, not a disc.
    if len(top)==1 and not rest:
        p=top[0]['poly']
        if 4*math.pi*p.area/p.length**2>.97: rest,top=top,[]
    out=[]
    body=unary_union([t['poly'] for t in top]) if top else None
    if body is not None and not body.is_empty:
        inner=[i for i in rest if i['line'] is not None and i['line'].intersects(body.buffer(-1))]
        # Lines so dense that they would swallow the shape: stay with the line drawing.
        if inner and unary_union([i['line'].buffer(i['sw']/2) for i in inner]).intersection(body).area>.62*body.area: rest=items; top=[]; body=None
    for t in top: out+= [(t['d'],ink),(t['d'],ink,round(t['sw'],2))]
    over=[]
    for i in rest:
        col=ink; sw=round(i['sw'],2)
        if body is not None:
            g=i['line'] if i['line'] is not None else Point(i['pts'][0])
            if body.contains(g): col=T
            elif g.intersects(body.buffer(-1.2)) and i['line'] is not None and not i['fill']:
                a,b=lines(g.difference(body)),lines(g.intersection(body.buffer(-t['sw']/2)))
                if a: out.append((a,ink,sw))
                if b: over.append((b,T,round(sw*.9,2)))
                continue
        dst=over if col==T else out
        if i['fill']: dst.append((i['d'],col))
        elif i['line'] is None or i['line'].length<.05: x,y=i['pts'][0]; dst.append((f'M{n(x)} {n(y)}H{n(x+.01)}',col,sw))
        else: dst.append((i['d'],col,round(sw*(.9 if col==T else 1),2)))
    # join neighbours of one kind to keep files small
    res=[]
    for s in out+over:
        if len(s)>2 and res and len(res[-1])>2 and res[-1][1:]==s[1:]: res[-1]=(res[-1][0]+s[0],*s[1:])
        else: res.append(s)
    return res
def from_mark(svg,tile):
    d=re.search(r' d="([^"]+)"',svg)[1]; p=SP(d); p.approximate_arcs_with_cubics(); x0,y0,x1,y1=p.bbox(); w,h=x1-x0,y1-y0
    size=52 if max(w,h)/min(w,h)>1.35 else 48; k=size/max(w,h)
    q=p*Matrix(f'translate({54-k*(x0+x1)/2},{54-k*(y0+y1)/2}) scale({k})'); q.reify()
    d=d_of(list(q)); ink=S if tile in('amber','light_pink') else W
    return [(d,ink),(d,ink,.9)] if max(w,h)/min(w,h)>3 else [(d,ink)]   # long thin wordmarks get a little weight

# ---- Building the library: python3 library.py <lawnicons folder> <simple-icons folder>  ->  library/library.json
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def one(a):
    k,name,kind,src,hexa=a
    try:
        t=tile_for(hexa) if hexa else tile_by_name(name,k)
        s=from_mark(src,t) if kind=='mark' else from_lines(src,t)
        return k,name,t,s,kind
    except Exception as e: return k,name,None,repr(e),kind
def main(law,si):
    import html,keyword
    from multiprocessing import Pool
    from collections import defaultdict
    law,si=Path(law),Path(si); hand=json.loads((Path(__file__).parent/'apps.json').read_text())
    raw=(law/'app/assets/appfilter.xml').read_text()
    items=[(c,d,html.unescape(html.unescape(x))) for c,d,x in re.findall(r'<item\s+component="ComponentInfo\{([^}]+)\}"\s+drawable="([^"]+)"\s+name="([^"]*)"',raw)]
    items=[i for i in items if re.fullmatch(r'[\w.]+/[\w.$\-]+',i[0])]
    comp={c:k for k,v in hand.items() for c in v['components']}
    # A package or a drawing that belongs to exactly one drawn icon goes to that icon.
    pk,dr=defaultdict(set),defaultdict(set)
    for c,k in comp.items(): pk[c.split('/')[0]].add(k)
    for c,d,_ in items:
        if c in comp: dr[d].add(comp[c])
    extra,lib,names={},defaultdict(list),defaultdict(lambda:defaultdict(int))
    for c in re.findall(r'<calendar component="ComponentInfo\{([^}]+)\}"',raw):
        if c not in comp: extra[c]='calendar'
    for c,d,x in items:
        if c in comp: continue
        p=pk[c.split('/')[0]] if c.split('/')[0] in pk else ()
        if len(p)==1: extra[c]=next(iter(p))
        elif len(dr.get(d,()))==1: extra[c]=next(iter(dr[d]))
        else: lib[d].append(c); names[d][x.split(' ~~ ')[-1].strip() or d]+=1
    data=json.loads((si/'data/simple-icons.json').read_text()); marks={}
    for m in data:
        for t in [m['title'],*m.get('aliases',{}).get('aka',[])]: marks.setdefault(norm(t),m)
    jobs=[]; bad=set('abstract assert boolean break byte case catch char class const continue default do double else enum extends final finally float for goto if implements import instanceof int interface long native new package private protected public return short static strictfp super switch synchronized this throw throws transient try void volatile while true false null'.split())
    rename={}
    for d,cs in lib.items():
        name=max(names[d].items(),key=lambda t:(t[1],-len(t[0])))[0]; key=re.sub('[^a-z0-9_]','_',d.lower()); key=key if key[0].isalpha() else 'app_'+key
        if key in bad or key in hand or key in('pack_icon',) or re.match(r'(own|lib)_\d',key) or key.endswith(('_bg','_fg')): key+='_app'
        assert key not in rename.values(),key
        rename[d]=key; m=marks.get(norm(name)); slug=norm(name)
        if m and len(slug)>2 and any(slug in norm(c.split('/')[0]) for c in cs) and (si/f"icons/{m['slug']}.svg").exists(): jobs.append((key,name,'mark',(si/f"icons/{m['slug']}.svg").read_text(),m['hex']))
        elif (law/f'svgs/{d}.svg').exists(): jobs.append((key,name,'line',str(law/f'svgs/{d}.svg'),m['hex'] if m and len(slug)>4 else None))
        else: print('no drawing',d)
    with Pool(4) as p: res=p.map(one,jobs,chunksize=60)
    back={v:k for k,v in rename.items()}; out={}; fail=[]
    for k,name,t,s,kind in res:
        if not t or not s: fail.append((k,s)); continue
        out[k]=dict(name=name,tile=t,kind=kind,shapes=s,apps=sorted(set(lib[back[k]])))
    (Path(__file__).parents[1]/'library/library.json').write_text(json.dumps(dict(icons=out,extra=extra),ensure_ascii=False,separators=(',',':')))
    from collections import Counter
    print(len(out),'library icons,',sum(v['kind']=='mark' for v in out.values()),'real brand marks;',sum(len(v['apps']) for v in out.values()),'app names;',len(extra),'more names for hand-drawn icons; failed',len(fail),fail[:8])
    print(Counter(v['tile'] for v in out.values()).most_common()); print(Counter(extra.values()).most_common(25))
    print('apps covered:',len({c.split('/')[0] for v in out.values() for c in v['apps']}|{c.split('/')[0] for c in [*comp,*extra]}))
if __name__=='__main__': main(*sys.argv[1:3])
