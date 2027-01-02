# Draws every icon once and writes both the Android drawables and an SVG preview.
# Canvas 108x108; the launcher shows about the middle 72 (18 to 90), so colour runs past the edge.
# Each icon: name -> (background shapes, foreground shapes). Shape: (path, colour[, stroke width]).
import re,json,glob,sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
HERE=Path(__file__).parent; ROOT=HERE.parent; RES=ROOT/'app/src/main/res'
SLATE,WHITE,CORAL,PINK,AMBER,TEAL,GREEN,BLUE='#626D99','#F8FAFC','#FF797C','#FF518E','#FFC689','#31CFCC','#75C597','#33ACF0'
SKY,PEACH,AMBER2='#5EC9FF','#FFDDB4','#FFB56B'
FULL='M0 0H108V108H0Z'
c=lambda x,y,r:f'M{x-r} {y}A{r} {r} 0 1 0 {x+r} {y}A{r} {r} 0 1 0 {x-r} {y}Z'
rr=lambda x,y,w,h,r:f'M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}A{r} {r} 0 0 1 {x+w-r} {y+h}H{x+r}A{r} {r} 0 0 1 {x} {y+h-r}V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z'
_f=None
def text(s,cx,cy,h,w=None):
    global _f
    _f=_f or TTFont(HERE/'fonts/nunito-900.woff2')
    gs,cm,x,out=_f.getGlyphSet(),_f.getBestCmap(),0,[]
    for ch in s: out.append((cm[ord(ch)],x)); x+=gs[cm[ord(ch)]].width
    b=BoundsPen(gs)
    for g,dx in out: gs[g].draw(TransformPen(b,(1,0,0,1,dx,0)))
    x0,y0,x1,y1=b.bounds; k=min(h/(y1-y0),w/(x1-x0) if w else 9); p=SVGPathPen(gs,ntos=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'))
    for g,dx in out: gs[g].draw(TransformPen(p,(k,0,0,-k,cx+k*(dx-(x0+x1)/2),cy+k*(y0+y1)/2)))
    return p.getCommands()
ICONS={
 'dominos':([(FULL,BLUE),('M0 0H108V108Z',PINK)],[('M0 0L108 108',WHITE,4),(c(70,38,7.5),WHITE),(c(31,54,7.5),WHITE),(c(54,77,7.5),WHITE)]),
 'app_9292':([(FULL,WHITE),('M0 0H54V54H0ZM54 54H108V108H54Z',SLATE)],[(text('9',37.5,38,23),WHITE),(text('2',70.5,38,23),SLATE),(text('9',37.5,70,23),SLATE),(text('2',70.5,70,23),WHITE)]),
 'jumbo':([(FULL,AMBER),('M0 0H108V33H0Z',AMBER2)],[('M40 10V31A14 14 0 0 0 68 31V10',SLATE,4.5),(c(41,57,4.5),SLATE),(c(67,57,4.5),SLATE),('M44 66H64A10 10 0 0 1 44 66Z',SLATE),('M48.5 72.5Q54 68.5 59.5 72.5A10 10 0 0 1 48.5 72.5Z',PINK)]),
 'spotify':([(FULL,GREEN),(c(54,54,29),SLATE)],[('M37 46Q56 39 73 49',WHITE,6.5),('M39.5 56.5Q55 51 69 59',WHITE,5.5),('M42 66Q54 62 65 68',WHITE,4.5)]),
 'weather':([(FULL,BLUE),(c(66,42,21),SKY),(c(66,42,14),AMBER)],[('M0 108V70H18A13 13 0 0 1 37 58A17 17 0 0 1 68 62A14 14 0 0 1 92 72V108Z',WHITE),('M0 108V84H30A11 11 0 0 1 50 80A12 12 0 0 1 72 84H108V108Z','#DDE6F5')]),
}
import art
ICONS={**art.build(text),**ICONS}
import set2  # approved for 2.0: the BerichtenBox-style redraws
ICONS.update(set2.N2)
import set3  # approved for 3.0
ICONS.update(set3.N3)
import set4  # 3.1: Google set and GIPHY
ICONS.update(set4.N4)
import set5  # 5.1: requested apps
ICONS.update(set5.N5)
import set6  # 5.5: requests made in the app
ICONS.update(set6.N6)
import set7  # 5.6: change requests
ICONS.update(set7.N7)
import set8  # 5.8: change requests
ICONS.update(set8.N8)
import set9  # 5.9: whole-pack check
ICONS.update(set9.N9)
import set10  # 5.10: Amazon's arrow
ICONS.update(set10.N10)
import set11  # 5.13: a request
ICONS.update(set11.N11)
import set12  # 5.14: checked against STYLE.md
ICONS.update(set12.recolour(ICONS))
import set13  # 5.14: the palette
ICONS.update(set13.palette(ICONS))
import set14  # 5.16
ICONS.update(set14.N14)
import set15  # 5.17: the biggest apps
ICONS.update(set15.N15)
import set16  # 5.21: the pack's own icons
ICONS['pack_icon']=set16.PACK
import set17; ICONS['disney_plus']=set17.DISNEY; ICONS['zekur']=set17.ZEKUR
import set18; ICONS['vgz']=set18.VGZ
import set19; ICONS['teletekst']=set19.TELETEKST; ICONS['twitchcon']=set19.TWITCHCON
import set20; ICONS['maps']=set20.maps(ICONS['maps'][1]); ICONS['mcdonalds']=set20.MCD; ICONS['shazam']=set20.SHAZAM
import set21; ICONS['ultimea']=set21.ULTIMEA
import set22; ICONS['vasttrafik']=set22.VT_MARK; ICONS['tikkie']=set22.TIKKIE; ICONS['tiktok_lite']=set22.lite(ICONS['tiktok'])
import set23; ICONS['kaja']=set23.KAJA
import set24; ICONS['weather']=set24.WEATHER
import set25; ICONS['files'],ICONS['my_files']=set25.FILES,set25.MY_FILES  # 5.33
import set26; set26.yellow(ICONS); ICONS.update(set26.N26); set26.room(ICONS)  # 5.34: the check of all icons
TILES_=['#535D87','#626D99','#F8FAFC']; bad_=[k for k,v in ICONS.items() if v[0][0][1] in TILES_ and k!='app_9292']   # STYLE.md, Palette
if bad_: sys.exit('Old dark, slate or plain white background: '+', '.join(bad_))
LABEL=json.loads((HERE/'apps.json').read_text())
def vec(shapes):
    o=['<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">']
    for s in shapes:
        o.append(f'  <path android:pathData="{s[0]}" '+(f'android:strokeColor="{s[1]}" android:strokeWidth="{s[2]}" android:strokeLineCap="round" android:strokeLineJoin="round"/>' if len(s)>2 else f'android:fillColor="{s[1]}"/>'))
    return '\n'.join(o+['</vector>\n'])
def svg(n):
    return ''.join(f'<path d="{s[0]}" '+(f'fill="none" stroke="{s[1]}" stroke-width="{s[2]}" stroke-linecap="round" stroke-linejoin="round"/>' if len(s)>2 else f'fill="{s[1]}"/>') for l in ICONS[n] for s in l)
LOCK=HERE/'approved.json'
def lock():
    "Stop if any icon differs from its approved drawing and was not named with --change a,b,c."
    import hashlib,sys
    now={k:hashlib.sha256(svg(k).encode()).hexdigest()[:16] for k in ICONS}
    ask=set(sys.argv[sys.argv.index('--change')+1].split(',')) if '--change' in sys.argv else set()
    old=json.loads(LOCK.read_text()) if LOCK.exists() else now
    moved={k for k in now if old.get(k)!=now[k]}
    if moved-ask: raise SystemExit(f'STOPPED: these icons changed but were not asked for: {sorted(moved-ask)}')
    LOCK.write_text(json.dumps(now,indent=1)); print('changed:',sorted(moved) or 'nothing')
def af_text(items): return '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'+'\n'.join(items)+'\n</resources>\n'
def library(pub):
    "The big library (see library.py): one file per icon, with the drawing inside it."
    import library as L
    d=json.loads((ROOT/'library/library.json').read_text()); set10.library(d['icons']); set13.library(d['icons']); out=ROOT/'library/res'
    for sub in('drawable-anydpi-v26','values'):
        (out/sub).mkdir(parents=True,exist_ok=True)
        for f in (out/sub).iterdir(): f.unlink()
    (out/'values/tiles.xml').write_text('<resources>\n'+''.join(f'  <color name="tile_{k}">{v}</color>\n' for k,v in L.TILES.items())+'</resources>\n')
    items=[f'  <item component="ComponentInfo{{{c}}}" drawable="{k}"/>' for c,k in d['extra'].items()]
    for k,v in d['icons'].items():
        assert re.fullmatch('[a-z][a-z0-9_]*',k) and k not in ICONS,k
        body=vec(v['shapes']).replace(' xmlns:android="http://schemas.android.com/apk/res/android"','')
        (out/f'drawable-anydpi-v26/{k}.xml').write_text(f'<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@color/tile_{v["tile"]}"/><foreground>{body}</foreground></adaptive-icon>')
        items+=[f'  <item component="ComponentInfo{{{c}}}" drawable="{k}"/>' for c in v['apps']]
    names=sorted(d['icons'],key=lambda k:d['icons'][k]['name'].lower())
    (ROOT/'app/src/main/assets/library.tsv').write_text(''.join(k+'\t'+re.sub(r'\s+',' ',d['icons'][k]['name'])+'\n' for k in names))
    print(len(names),'library icons'); return items,names
LIB=400     # room in Sorbet Gradient for library icons of the apps on the phone
def days():
    "The calendar icon for every day of the month: the same drawing with another number."
    bg,fg=ICONS['calendar']; num=lambda d:set26.place('calendar',text(str(d),54,62.5,18)); assert fg[-1][0]==num(14),'the number must be the last shape'
    return [(f'calendar_{d}',bg,[*fg[:-1],(num(d),*fg[-1][1:])]) for d in range(1,32)]
def af_days(af):
    "Tells launchers that can do it to pick the drawing of today's date. The others keep using the normal one."
    return af.replace('</resources>',''.join(f'  <calendar component="ComponentInfo{{{c}}}" prefix="calendar_"/>\n' for c in LABEL['calendar']['components'])+'</resources>')
FADES=300   # room in Sorbet Gradient for gradients
# Brands whose real icon is a gradient: with soft gradients on, their background gets these colours instead of a shade of its own.
FADE={'my_dhl':['#FFE49C','#FAC662'],'instagram':['#FFC689','#FF5C93','#9A7BE8'],'messenger':['#5AA2FF','#8A7BF2','#F57FC0'],'canva':['#4FC9DC','#7F8EF0','#A77BE6'],'picsart':['#5FC3E8','#9A84EC','#D873D0'],'shazam':['#5CC4FF','#4C8CF0'],
    'disney_plus':['#3AA2E2','#2A88CC','#2A6DB8'],'zekur':['#3BAEB8','#2A8593'],'vgz':set18.VGZ_FADE,'mcdonalds':['#F67F7C','#E25A66']} # calmer, so the light plus and dot stay clear
def app_files(pub,af,dr):
    "What the app needs to draw icons, and the empty pack it fills in."
    own=lambda n:set16.CUSTOM if n=='pack_icon' else ICONS[n]  # the app uses this list to make Sorbet Gradient, which has its own icon
    data={'icons':{n:{'name':LABEL[n]['name'] if n in LABEL else 'Sorbet','bg':own(n)[0],'fg':own(n)[1],'apps':LABEL[n]['components'] if n in LABEL else []} for n in [*pub,'pack_icon']},'fades':FADE,'days':[fg[-1][0] for _,_,fg in days()],'library':LIB}
    (ROOT/'app/src/main/assets/icons.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
    T=ROOT/'custom/src/main'; (T/'assets').mkdir(parents=True,exist_ok=True)
    for d in('drawable','drawable-anydpi-v26','xml','color'):
        (T/'res'/d).mkdir(parents=True,exist_ok=True)
        for f in (T/'res'/d).iterdir(): f.unlink()
    empty=vec([(FULL,SLATE)])
    ad=lambda n:f'<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n  <background android:drawable="@drawable/{n}_bg"/>\n  <foreground android:drawable="@drawable/{n}_fg"/>\n</adaptive-icon>\n'
    for n in [*pub,'pack_icon',*(d for d,_,_ in days()),*(f'lib_{i:03d}' for i in range(LIB))]:
        (T/f'res/drawable/{n}_bg.xml').write_text(empty); (T/f'res/drawable-anydpi-v26/{n}.xml').write_text(ad(n))
        (T/f'res/drawable/{n}_fg.xml').write_text(empty)
    for i in range(FADES): (T/f'res/color/fade_{i:03d}.xml').write_text('<selector xmlns:android="http://schemas.android.com/apk/res/android"><item android:color="#FFFFFF"/></selector>\n')
    (T/'res/xml/fades.xml').write_text('<fades first="@color/fade_000"/>\n')  # tells the app the number of the first one
    for k,v in(('appfilter',af),('drawable',dr)): (T/f'res/xml/{k}.xml').write_text(v); (T/f'assets/{k}.xml').write_text(v)
def main():
    lock()
    for d in('drawable','drawable-anydpi-v26','xml'): (RES/d).mkdir(parents=True,exist_ok=True)
    for d in('drawable','drawable-anydpi-v26'):
        for f in glob.glob(str(RES/d/'*.xml')): Path(f).unlink()
    for n,bg,fg in [*((n,*i) for n,i in ICONS.items()),*days()]:
        assert re.fullmatch('[a-z][a-z0-9_]*',n)
        (RES/f'drawable/{n}_bg.xml').write_text(vec(bg)); (RES/f'drawable/{n}_fg.xml').write_text(vec(fg))
        (RES/f'drawable-anydpi-v26/{n}.xml').write_text(f'<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n  <background android:drawable="@drawable/{n}_bg"/>\n  <foreground android:drawable="@drawable/{n}_fg"/>\n</adaptive-icon>\n')
    pub=[n for n in ICONS if n!='pack_icon']
    items=[f'  <item component="ComponentInfo{{{c}}}" drawable="{n}"/>' for n in pub for c in LABEL[n]['components']]
    # Generic shortcuts some launchers use for the dock, instead of an app's own name.
    items+=[f'  <item component=":{a}" drawable="{b}"/>' for a,b in(('PHONE','phone'),('CONTACTS','contacts'),('SMS','messages'),('CAMERA','camera'),('BROWSER','chrome'),('CALENDAR','calendar'),('CLOCK','clock'),('EMAIL','gmail'),('GALLERY','google_photos'))]
    hand_af=af_days(af_text(items)); more=library(pub); items+=more[0]; af=af_days(af_text(items))
    (RES/'xml/appfilter.xml').write_text(af); (ROOT/'app/src/main/assets/appfilter.xml').write_text(af)
    dr='<?xml version="1.0" encoding="utf-8"?>\n<resources>\n  <version>1</version>\n  <category title="All"/>\n'+'\n'.join(f'  <item drawable="{n}"/>' for n in pub)+'\n</resources>\n'
    hand_dr=dr; dr=dr.replace('</resources>','  <category title="More apps"/>\n'+'\n'.join(f'  <item drawable="{n}"/>' for n in more[1])+'\n</resources>')
    (RES/'xml/drawable.xml').write_text(dr); (ROOT/'app/src/main/assets/drawable.xml').write_text(dr)
    app_files(pub,hand_af,hand_dr)
    # checks
    a=(RES/'xml/appfilter.xml').read_text(); assert a==(ROOT/'app/src/main/assets/appfilter.xml').read_text()
    for n in set(re.findall('drawable="([^"]+)"',a+dr)): assert (RES/f'drawable-anydpi-v26/{n}.xml').exists() or n in more[1],n
    print('apps with no drawing:',[k for k in LABEL if k not in ICONS],'extra:',[k for k in pub if k not in LABEL])
    print(len(pub),'icons,',len(items),'mappings; unmapped:',[n for n in pub if not LABEL[n]['components']])
if __name__=='__main__': main()
