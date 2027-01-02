# Measures rules 11 (room on the outside) and 12 (visually centred) for every drawn icon, and works out ROOM for set26.py.
#   python3 -B check_room.py          report what is off
#   python3 -B check_room.py write    recalculate ROOM from the untouched drawings
# The visual middle lies between the middle of the box and the weight of the shape:
#   weight = average of the centre of mass (holes solid, pale parts light), of the shape stretched around it, and of the circle around it
#   SHARE  = how far towards it. In 361 store icons, designers who shift a logo go 41-57% of the way; all the way is the worst guess of all.
#   loose shapes (words, lines) go three quarters as far, shapes moving up 70% as far (they stand on a base), nobody further than MOST
#   a word inside a shape is a second middle: halfway between the two (PostNL)
import sys,json,re,subprocess,tempfile,os,numpy as np,shapely
from pathlib import Path
from PIL import Image
from scipy.ndimage import binary_fill_holes,binary_opening
SHARE,MOST=.6,2.4; LABEL='postnl pathe line albert_heijn imo picnic npo_start'.split()
WRITE=sys.argv[1:2]==['write']; SRC=Path('set26.py')
if WRITE: SRC.write_text(re.sub(r'ROOM=\{.*\}','ROOM={}',SRC.read_text()))
sys.path.insert(0,'.'); import icons as ICO
A=ICO.ICONS; K=sorted(k for k in A if k!='pack_icon'); TMP=tempfile.mkdtemp()
EDGE='angry_birds_2 listonic crayon amazon berichtenbox my_dhl jumbo facebook app_9292'.split()   # run off the edge on purpose
STAY={'twitchcon':(0.875,54.0,57.5,54.0,57.5),
      'shop':(0.955,54.128,54.072,54.128,55.572),'skyshowtime':(0.9,54.687,53.917,54.0,55.5)}   # placed by eye with the user: never recalculated
ONLY={'eventim':1}                      # only the first n shapes decide the middle: the star, not the flag
P=lambda l:''.join(f'<path d="{a[0]}" '+(f'fill="none" stroke="{a[1]}" stroke-width="{a[2]}" stroke-linecap="round" stroke-linejoin="round"/>' if len(a)>2 and a[2] else f'fill="{a[1]}"/>') for a in l if a[0])
JS="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all(process.argv.slice(2).map(async f=>{const p=await b.newPage({viewport:{width:3240,height:500}});await p.goto('file://'+f);await p.screenshot({path:f.replace('html','png'),fullPage:true,omitBackground:true})}));await b.close()})()"
Path(TMP,'s.js').write_text(JS); F=[]
for n,f in(('full',lambda k:[*A[k][0],*A[k][1]]),('bg',lambda k:A[k][0]),('core',lambda k:[*A[k][0],*A[k][1][:ONLY.get(k)]])):
    p=f'{TMP}/{n}.html'; F.append(p); Path(p).write_text('<body style="margin:0;background:transparent;width:3240px;display:flex;flex-wrap:wrap">'+''.join(f'<svg viewBox="0 0 108 108" width=216 height=216>{P(f(k))}</svg>' for k in K))
subprocess.run(['node',f'{TMP}/s.js',*F],check=True); full,bg,core=(np.array(Image.open(p.replace('html','png')).convert('RGBA')).astype(float)[...,:3] for p in F)
INS=shapely.box(40.3,40.3,67.7,67.7).buffer(22.3,64); TILE=INS.exterior
def margin(x,y): p=shapely.points(x,y); d=shapely.distance(p,TILE); return float(np.where(shapely.contains(INS,p),d,-d).min())
def cell(a,i): return a[i//15*216:i//15*216+216,i%15*216:i%15*216+216]
def middle(i):
    w=np.abs(cell(core,i)-cell(bg,i)).sum(2); on=w>25; sil=binary_fill_holes(on); v=np.where(on,np.clip(w/300,.2,1)**.5,0); v[sil&~on]=v[on].mean()
    y,x=np.nonzero(sil); t=v[y,x]; c=np.array([(x*t).sum(),(y*t).sum()])/t.sum()/2+.25
    g=shapely.MultiPoint(np.c_[x,y][::3]/2+.25).convex_hull; h=g.centroid; r=shapely.minimum_bounding_circle(g).centroid
    box=np.array([x.min()+x.max(),y.min()+y.max()])/4+.25; move=(c+[h.x,h.y]+[r.x,r.y])/3-box
    move*=SHARE*float(np.interp(len(x)/4/g.area,[.72,.93],[.75,1])); move[1]*=.7 if move[1]>0 else 1
    move*=min(1,MOST/max(1e-6,np.hypot(*move)))
    if K[i] in LABEL:
        p=cell(core,i); u,n=np.unique(p[sil].astype(int),axis=0,return_counts=True); inn=sil&(np.abs(p-u[n.argmax()]).sum(2)>120); b,a=np.nonzero(binary_opening(inn))
        word=np.array([a.mean(),b.mean()])/2+.25; return (box+move+word)/2
    return box+move
INFO={}; R,rep={},[]
for i,k in enumerate(K):
    if k in EDGE: continue
    on=np.abs(cell(full,i)-cell(bg,i)).sum(2)>25; e=on&~(np.roll(on,1,0)&np.roll(on,-1,0)&np.roll(on,1,1)&np.roll(on,-1,1)); y,x=np.nonzero(e); x=x/2+.25; y=y/2+.25
    m=margin(x,y); c=middle(i); d=54-c; 
    if k in STAY or np.hypot(*d)<.4: t=c
    else: t=np.array([54.,54.])
    goal=8.5 if m<7.5 else 7.9; f=1
    while margin(t[0]+(x-c[0])*f,t[1]+(y-c[1])*f)<goal and f>.7: f-=.005
    if k in STAY: R[k]=STAY[k]
    elif f<1 or (t!=c).any(): R[k]=tuple(round(float(q),3) for q in(f,*c,*t))
    rep.append((k,round(m,1),round(f,3),*(round(float(q),1) for q in d)))
if WRITE: SRC.write_text(SRC.read_text().replace('ROOM={}','ROOM='+repr(R))); print(len(R),'icons placed')
else:
    bad=[r for r in rep if r[1]<7.4 or (np.hypot(r[3],r[4])>.8 and r[0] not in STAY)]
    print(*(f'{k}: room {m}, off by {x:+} {y:+}' for k,m,_,x,y in bad),sep='\n'); print(len(bad),'of',len(rep),'need a look')
