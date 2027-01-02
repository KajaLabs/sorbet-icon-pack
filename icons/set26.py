# 5.34: check of all icons against the style guide. Shapes measured on the 300 px store pictures
from set2 import *
from set12 import _d
from shapely.geometry import Point,Polygon,LineString,box
from shapely.ops import unary_union as U
from shapely.affinity import translate,scale,rotate
import math
DARK='#454C73'; sR,sY,sG,sB='#F28B90','#FFD09C','#8CCBA8','#6BBBEE'; YEL='#FFD97F'; N26={}
dot=lambda x,y,r:Point(x,y).buffer(r,48)
rb=lambda x0,y0,x1,y1,r:box(x0+r,y0+r,x1-r,y1-r).buffer(r,24)
line=lambda w,*p:LineString(p).buffer(w/2,24)
soft=lambda g,r:g.buffer(-r,24).buffer(r,24)          # round the outer corners
fill=lambda g,r:g.buffer(r,24).buffer(-r,24)          # round the inner corners
def bez(p0,p1,p2,n=24): return [((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]) for t in [i/n for i in range(n+1)]]
def put26(k,bg,parts,size=54,tall=None,dx=0,dy=0):
    b=U([g for g,_ in parts]).bounds; z=tall/(b[3]-b[1]) if tall else size/(b[2]-b[0])
    N26[k]=(F(bg),[(_d(translate(scale(g,z,z,origin=(0,0)),54+dx-(b[0]+b[2])/2*z,54+dy-(b[1]+b[3])/2*z)),c) for g,c in parts if not g.is_empty])

# AliExpress: the bag with the golden tick across it
bag=U([soft(Polygon([(56,82),(244,82),(262,268),(38,268)]),20),line(16,(106,110),*bez((106,90),(106,40),(150,40)),*bez((150,40),(194,40),(194,90)),(194,110))])
tick=soft(Polygon([(28,148),(92,148),(127,202),*bez((127,202),(190,132),(286,152)),*bez((286,152),(190,170),(116,282))]),4)
put26('aliexpress','#EC676C',[(bag.difference(tick.buffer(10,24)),W),(tick,'#FFC65C')],size=57)

def mk(k,bg,parts,tilt=0,size=56): # tilt, centre, and never wider or taller than size
    c=U([g for g,_ in parts]).envelope.centroid; o=[(rotate(g,tilt,origin=c),col) for g,col in parts]; e=U([g for g,_ in o]).bounds
    m=min(1,size/max(e[2]-e[0],e[3]-e[1])); o=[(scale(g,m,m,origin=(0,0)),col) for g,col in o]; e=U([g for g,_ in o]).bounds
    N26[k]=(F(bg),[(_d(translate(g,54-(e[0]+e[2])/2,54-(e[1]+e[3])/2)),col) for g,col in o if not g.is_empty])
badge=lambda x,y,z=27,r=6:rb(x,y,x+z,y+z,r)           # the square with a letter, as on Word and Excel

# Outlook: an open envelope with a letter, and the O in its square
back=soft(Polygon([(0,21),(28,0),(56,21),(56,40),(0,40)]),5); let=rb(8,9,48,46,4.5)
body=soft(Polygon([(0,10),(56,10),(56,54),(0,54)]),6); front=body.intersection(Polygon([(0,20),(28,39),(56,20),(56,60),(0,60)])); low=body.intersection(Polygon([(-6,58),(28,33),(62,58)]))
mk('outlook','#33ACF0',[(back,'#2F6FC1'),(let,W),(line(4.6,(18,19),(39,19)),'#8CCBF5'),(front,'#CBE8FB'),(low,'#E9F5FD'),(badge(-7,29).buffer(2.4,24),'#33ACF0'),(badge(-7,29),'#2F6FC1'),(dot(6.5,42.5,8.2).difference(dot(6.5,42.5,3.6)),W)])

# Teams: two people and the T in its square
b1=U([rb(55,115,168,230,32),rb(55,140,190,255,46),box(120,160,168,255)]).intersection(U([rb(55,115,168,255,32),rb(55,115,230,255,50)]).intersection(box(0,0,168,300)))
b2=rb(140,129,245,255,30).intersection(box(168,0,300,300)); sc=lambda g:scale(g,.27,.27,origin=(0,0))
mk('teams','#9D88E8',[(sc(b2),'#D5CBFA'),(sc(dot(199,90,32)),'#D5CBFA'),(sc(b1),W),(sc(dot(116,72,35)),W),(badge(6,42,25).buffer(2.4,24),'#9D88E8'),(badge(6,42,25),'#6F57C4'),(U([line(4.6,(13,49.5),(24,49.5)),line(4.6,(18.5,49.5),(18.5,60.5))]),W)])

# Sheets: a page like Docs, with a table on it
page=soft(Polygon([(0,0),(31,0),(44,13),(44,56),(0,56)]),5); fold=U([soft(Polygon([(30,0),(44,14),(30,14)]),1.2),Polygon([(31,2),(42,13),(31,13)])])
cells=[(box(x0,y0,x1,y1).intersection(rb(7,20,37,49,3.5)),'#4C9F72' if y0==20 else '#A9DBBE') for x0,x1 in((7,17.5),(20.5,37)) for y0,y1 in((20,28),(31,37.7),(40.7,49))]
mk('sheets','#75C597',[(page,W),(fold,'#CDEBD9'),*cells],-8)

# Drive: today's rounded triangle
hull=U([dot(150,95,48),dot(93,193,48),dot(207,193,48)]).convex_hull; tri=Polygon([(116,141),(184,141),(150,199)]); m=(199-141)/34
L2=lambda y:116+(y-141)/m; L3=lambda y:184-(y-141)/m
blue=Polygon([(0,141),(116,141),(L2(300),300),(0,300)]); green=Polygon([(0,0),(L3(0),0),(184,141),(0,141)])
B_=hull.intersection(blue); G_=hull.intersection(green)
put26('drive',DARK,[(G_,sG),(hull.difference(U([blue,green,tri])),sY),(B_,sB)],size=56)

# Google TV: the four-colour frame, no stand
fr=rb(36,67,264,233,28).difference(box(80,111,220,189))
put26('google_tv',DARK,[(fr.intersection(box(0,0,80,189)),sG),(fr.intersection(box(80,0,300,111)),sB),(fr.intersection(box(220,111,300,300)),sR),(fr.intersection(box(0,189,220,300)),sY)],size=57)

# Lens: a camera again, with the bump on top
ring=rb(62,84,238,238,42).difference(rb(88,110,212,212,17)); cut=[(182,0),(182,84),(199,112),(199,160)]
put26('lens',DARK,[(U([ring.intersection(Polygon([(0,0),*cut[:3],(150,112),(150,147),(0,147)])),Polygon([(116,90),(134,62),(167,62),(199,110),(116,110)])]),sB),
 (ring.intersection(Polygon([*cut[:3],(199,160),(300,160),(300,0)])),sY),(ring.intersection(box(0,172,152,300)),sR),(dot(150,161,31),sB),(dot(211,211,22),sG)],size=54)

# Google One: all four colours
st=rb(141,45,193,255,26); top=Polygon([(100,0),(250,0),(250,73),(193,78),(141,121),(100,121)]); bot=Polygon([(141,172),(193,210),(193,300),(141,300)])
arm=line(52,(110,116),(167,71)); red=U([st.intersection(top),arm.intersection(top).intersection(box(141,0,193,300))])
put26('google_one',DARK,[(arm.intersection(box(0,0,160,300)),sY),(st,sB),(red,sR),(st.intersection(bot),sG)],tall=56)

# Bitwarden: the white shield with its right half open
sh=soft(Polygon([(68,62),(232,62),(232,168),*bez((232,168),(232,216),(150,256)),*bez((150,256),(68,216),(68,168))]),7)
op=Polygon([(150,86),(207,86),(207,168),*bez((207,168),(205,200),(150,228))])
put26('bitwarden','#6C8CF5',[(sh.difference(soft(op,3)),W)],tall=52)

# Contacts: the person from Google's icon
put26('contacts','#6C8CF5',[(U([rb(66,146,200,240,44),rb(66,190,140,240,10)]),'#BFD0FF'),(U([rb(98,146,234,240,46),rb(98,190,160,240,10)]),W),(dot(150,89,42),W)],tall=52)

# Messages: two overlapping bubbles with a soft tail
def bub(x0,y0,x1,y1): return rb(x0,y0,x1,y1,(y1-y0)/2-.01)
tail=Polygon([(84,186),(170,214),(170,232),*bez((170,232),(168,246),(156,241)),(100,206)])
fb=fill(U([bub(67,91,252,213),soft(tail,5)]),12)
put26('messages','#33ACF0',[(bub(48,66,228,186).difference(fb.buffer(7,24)),'#CBE8FB'),(fb,W)],size=57)

def yellow(icons): # brands whose own colour is bright yellow
    for k,m in {'ns':{S:'#3F5BA8'},'my_dhl':{},'pathe':{},'pathe_thuis':{}}.items():
        bg,fg=icons[k]; N26[k]=(F(YEL),[(a[0],m.get(a[1],a[1]),*a[2:]) for a in fg])

# 5.34: every icon keeps room on the outside and looks centred. Icon: how much smaller, its middle, and where that goes
ROOM={'alexa': (1, 54.0, 56.5, 54.0, 55.25), 'aliexpress': (0.925, 54.0, 54.0, 54.0, 54.0), 'authenticator': (0.955, 54.0, 54.0, 54.0, 54.0), 'balatro': (0.905, 52.0, 54.25, 52.91, 54.25), 'bitwarden': (1, 54.0, 54.0, 54.0, 55.03), 'bol': (0.985, 54.0, 54.0, 54.76, 54.0), 'browser': (0.89, 53.75, 54.25, 53.75, 54.25), 'canva': (0.955, 54.0, 54.0, 54.0, 54.0), 'clone_phone': (0.97, 53.0, 54.5, 53.0, 53.65), 'comfylink': (0.97, 54.0, 53.75, 54.0, 52.64), 'contacts': (1, 54.0, 54.0, 54.0, 52.36), 'disney_plus': (0.995, 54.25, 54.25, 54.25, 54.25), 'docs': (0.955, 55.0, 54.5, 55.0, 54.5), 'drive': (1, 54.0, 54.0, 54.0, 52.53), 'duolingo': (0.935, 54.0, 54.0, 54.0, 54.0), 'edge': (1, 54.0, 55.0, 54.86, 54.03), 'eneco': (1, 54.0, 55.75, 52.89, 54.95), 'eventim': (0.91, 54.0, 54.25, 54.0, 54.25), 'fedex': (0.955, 54.0, 54.0, 54.0, 54.0), 'files': (0.945, 54.0, 54.0, 54.0, 54.0), 'flightradar24': (0.92, 54.0, 54.0, 54.0, 54.0), 'flipkart': (0.975, 53.0, 54.0, 51.97, 54.0), 'gemini': (0.92, 54.0, 54.0, 54.0, 54.0), 'google_home': (1, 54.0, 54.0, 54.0, 52.67), 'google_one': (0.98, 54.25, 54.0, 52.96, 54.92), 'google_translate': (0.92, 54.0, 53.5, 54.0, 53.5), 'google_tv': (0.99, 54.0, 54.0, 54.0, 54.0), 'grok': (0.925, 54.0, 54.0, 54.0, 54.0), 'hearth': (0.865, 54.0, 55.25, 54.0, 53.76), 'hollandsnieuwe': (0.96, 54.5, 52.25, 56.04, 52.25), 'hoogvliet': (1, 54.5, 54.25, 54.5, 52.89), 'imo': (0.965, 54.0, 54.0, 54.0, 54.0), 'ir_remote': (0.92, 54.0, 54.0, 54.0, 54.0), 'jlab': (0.955, 54.0, 54.0, 54.0, 54.0), 'kaja': (0.955, 54.0, 54.0, 54.0, 54.0), 'klarna': (1, 53.0, 54.0, 54.42, 54.0), 'linkedin': (1, 54.0, 54.0, 54.0, 53.03), 'liseberg': (1, 54.0, 53.75, 54.0, 52.62), 'love_counter': (1, 53.75, 54.25, 53.75, 55.21), 'maps': (1, 54.0, 53.5, 54.0, 54.89), 'marktplaats': (1, 54.0, 54.0, 54.0, 52.61), 'mcdonalds': (0.99, 54.0, 54.0, 54.0, 54.0), 'medgemak': (0.95, 56.0, 53.5, 56.0, 53.5), 'mercado_libre': (0.92, 54.0, 54.0, 54.0, 54.0), 'messages': (0.995, 54.0, 54.0, 54.0, 54.0), 'microsoft_onedrive': (0.955, 54.0, 54.0, 54.0, 53.27), 'microsoft_word': (1, 54.25, 53.5, 53.26, 53.5), 'mijn_delta': (1, 54.0, 54.0, 54.0, 52.93), 'native_camera': (0.99, 54.0, 54.0, 54.0, 54.0), 'notes': (0.995, 55.25, 54.25, 55.25, 54.25), 'npo_start': (0.905, 54.0, 54.0, 54.0, 54.0), 'outlook': (1, 55.0, 53.0, 53.69, 53.0), 'overstap': (0.89, 54.0, 54.0, 54.0, 54.0), 'ovpay': (0.99, 54.0, 54.0, 54.0, 54.0), 'photos': (1, 55.25, 53.25, 55.25, 52.5), 'picnic': (0.935, 54.0, 54.0, 54.0, 54.0), 'picsart': (1, 54.0, 54.0, 54.75, 54.78), 'plum_widgets': (0.935, 54.0, 52.75, 54.0, 52.75), 'podimo': (1, 54.0, 54.0, 54.0, 54.74), 'postnl': (1, 54.0, 54.0, 55.13, 54.0), 'quora': (1, 55.0, 55.0, 54.08, 53.99), 'rabobank': (0.94, 53.0, 54.0, 54.0, 54.0), 'rar': (0.955, 54.0, 54.0, 54.0, 54.0), 'recorder': (0.955, 54.0, 54.0, 54.0, 54.0), 'reddit': (1, 54.0, 54.0, 54.0, 53.08), 'rednote': (0.995, 54.25, 54.0, 54.25, 54.0), 'rewards': (1, 54.0, 54.0, 54.0, 55.29), 'shop': (0.955, 54.0, 54.0, 54.0, 54.0), 'skyshowtime': (0.92, 54.0, 54.0, 54.0, 54.0), 'sound_connect': (1, 52.5, 54.25, 54.5, 53.48), 'stash': (1, 54.0, 56.5, 54.0, 54.68), 'teams': (0.975, 55.0, 53.75, 53.91, 52.61), 'telegram': (1, 54.25, 53.75, 52.59, 53.75), 'teletekst': (0.95, 54.0, 54.75, 54.0, 54.75), 'tikkie': (0.98, 55.25, 52.25, 55.25, 53.15), 'tiktok_lite': (0.96, 52.5, 52.5, 52.5, 52.5), 'truecaller': (1, 56.75, 54.0, 55.14, 54.0), 'twitch': (1, 54.0, 53.25, 54.81, 54.29), 'twitchcon': (0.875, 54.0, 57.5, 54.0, 57.5), 'uc_browser': (1, 54.0, 54.0, 54.91, 54.0), 'vasttrafik': (0.89, 53.0, 54.0, 53.0, 54.0), 'vgz': (0.92, 54.0, 54.0, 54.0, 53.25), 'videos': (1, 58.0, 54.0, 57.05, 54.0), 'warframe': (0.92, 54.0, 54.0, 54.0, 53.24), 'wawawawa': (0.835, 54.5, 53.75, 54.5, 54.62), 'weather': (1, 54.0, 54.0, 54.0, 53.2), 'weibo': (1, 54.0, 54.0, 54.93, 52.67), 'yahoo_mail': (0.86, 57.0, 50.5, 55.39, 51.48), 'yt_studio': (0.94, 54.0, 54.0, 54.0, 54.0), 'ytdlp': (0.87, 54.0, 52.75, 54.0, 51.36), 'zekur': (0.995, 54.0, 54.0, 55.51, 54.0), 'zoom': (0.995, 54.0, 54.0, 54.0, 54.0)}
def room(icons):
    from svgelements import Path as P,Matrix
    for k,(f,x,y,tx,ty) in ROOM.items():
        bg,fg=icons[k]; m=Matrix(f'translate({tx},{ty}) scale({f}) translate({-x},{-y})')
        def t(a): p=P(a[0])*m; p.reify(); return p.d()
        icons[k]=(bg,[(t(a),a[1],*([round(a[2]*f,2)] if len(a)>2 and a[2] else a[2:])) for a in fg])
