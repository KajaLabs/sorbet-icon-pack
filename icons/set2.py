# The whole pack in the BerichtenBox style: one solid tile, one big filled object, bold inner lines, one accent.
# These replace the drawings of the same name in art.py. Tilt only a few loose paper objects.
from pathlib import Path
from art import *
import sys
text=sys.modules['icons'].text if 'icons' in sys.modules else sys.modules['__main__'].text
HERE=Path(__file__).parent; FULL='M0 0H108V108H0Z'
def old(v):
    ns={'__file__':str(HERE/'art.py'),'__name__':'old'}; exec((HERE/f'versions/art_{v}.py').read_text(),ns); return ns['build'](text)
V14=old('1.4'); V15=old('1.5'); V112=old('1.12')
F=lambda col:[(FULL,col)]
X=lambda s,x,y,h,col,w=None:(text(s,x,y,h,w),col)
tilt=lambda a,L:[(rot(d,a),*k) for d,*k in L]
def zoom(L,f,dx=0,dy=0): return [(tf(x[0],(f,0,0,f,54-54*f+dx,54-54*f+dy)),x[1],*(w*f for w in x[2:])) for x in L]
def paint(L,m): return [(x[0],m.get(x[1],x[1]),*x[2:]) for x in L]
R=lambda x,y,s,col:[(play(x,y,s),col),(play(x,y,s),col,4*s)]
N2={}
def put(k,tile,L): N2[k]=(F(tile),L)
# paper and mail
put('outlook',B,tilt(-8,[(rr(29,35,54,39,5.5),W),('M31.5 39L56 57L80.5 39',L,5),(rr(22,49,27,27,6),B2),(c(35.5,62.5,6.7),W,4.6)]))
put('calendar',B,[(rr(31,33,46,46,6.5),W),('M31 46V39.5A6.5 6.5 0 0 1 37.5 33H70.5A6.5 6.5 0 0 1 77 39.5V46Z',A),('M43 28.5V37M65 28.5V37',S,5),X('14',54,62.5,18,S)])
put('wallet',B,[(rr(35,28,40,30,5),G),(rr(33,35,43,30,5),A),(rr(28,43,52,36,7),W),('M80 61H68',L,11),(c(68.5,61,2.6),B)])
put('docs',B,tilt(-8,[('M41 27H61L75 41V75A6 6 0 0 1 69 81H41A6 6 0 0 1 35 75V33A6 6 0 0 1 41 27Z',W),('M61 27V36A5 5 0 0 0 66 41H75Z',SK),('M44 51.5H66M44 61H66M44 70.5H57',L,5)]))
put('sheets',G,[(rr(30,29,48,50,6.5),W),('M30 42V35.5A6.5 6.5 0 0 1 36.5 29H71.5A6.5 6.5 0 0 1 78 35.5V42Z',G2),('M47 44.5V76.5M32.5 54H75.5M32.5 66.5H75.5',L,4.5)])
put('files',B,[('M29 38A5 5 0 0 1 34 33H47L53 39H74A5 5 0 0 1 79 44V60H29Z',A),(rr(28,45,52,33,6),W),('M46 67H62',L,5)])
put('my_files',SK,[('M29 37A5 5 0 0 1 34 32H47L53 38H74A5 5 0 0 1 79 43V60H29Z',B2),(rr(28,45,52,33,6),W),('M39 56H57',L,5)])
put('stash',V,[('M29 38A5 5 0 0 1 34 33H47L53 39H74A5 5 0 0 1 79 44V60H29Z',A),(rr(28,45,52,33,6),W),*R(52.5,61.5,.62,V)])
put('yahoo_mail',V2,[(rr(27,36,54,40,6),W),('M30 40.5L54 59L78 40.5',V,5),(c(76,36,11),P),X('y!',76,36.5,12,W)])
put('teletekst',S,[(rr(26,31,56,46,6.5),W),('M26 45V37.5A6.5 6.5 0 0 1 32.5 31H75.5A6.5 6.5 0 0 1 82 37.5V45Z',B),X('101',41,38.2,8,W),('M35 54H60',A,5),('M35 65.5H72',L,5)])
put('google_translate',B,[(rr(48,42,34,37,6),SK),wen(68,63,W,.95)[:2]+(4.4,),(rr(26,28,36,39,6),W),X('G',44,47.5,18,B)])
put('photos',C,tilt(-8,[(rr(28,30,52,48,6.5),W),(rr(33.5,35.5,41,37,3),SK),(cut(po(33,73,49,51,62,66,67,60,78,73),rr(33.5,35.5,41,37,3)),V2),(c(64,46,4.8),A)]))
put('maps',G,[(po(28,39,45,33,63,39,80,33,80,72,63,78,45,72,28,78),W),(po(28,39,45,33,63,39,80,33,80,72,63,78,45,72,28,78),W,4),('M45 36V69M63 42V75',L,4.5),('M54 63C47 53.5 42.5 49 42.5 41.5A11.5 11.500 0 0 1 65.5 41.500C65.5 49 61 53.5 54 63Z',C),(c(54,41.5,4.2),W)])
# devices and tools
put('camera',V,[(rr(43,30,22,14,4.5),W),(rr(26,37,56,40,8),W),(c(54,57,13),V2),(c(54,57,6.5),SK),(c(73,45.5,2.8),A)])
put('calculator',T,[(rr(33,27,42,54,7),W),(rr(39,33,30,12,3),S),*[(c(x,y,3.6),L) for x in(43,54) for y in(53.5,63.5,73.2)],(c(65,53.5,3.6),L),(rr(61.4,60,7.2,16.8,3.6),A)])
put('compass',T,[(c(54,54,26),W),(tf('M0 -18L6.5 0H-6.5Z',(.707,.707,-.707,.707,54,54)),C),(tf('M0 18L6.5 0H-6.5Z',(.707,.707,-.707,.707,54,54)),S),(c(54,54,2.6),W)])
put('ir_remote',T,tilt(12,[(rr(41,25,26,58,8),W),(c(54,36.5,5),C),*[(c(x,y,3.2),S) for x in(48.5,59.5) for y in(49,58.5,68)]]))
put('recorder',C,[(f'M{x} {54-h}V{54+h}',W,5.4) for x,h in((28,4),(38.4,12),(48.8,22),(59.2,14),(69.600,20),(80,6))])
put('videos',V2,[(rr(26,33,56,42,7),W),*[(rr(x,y,4.6,5.2,1.6),L) for x in(30,73.4) for y in(38,51.4,64.8)],*R(52,54,.9,V2)])
put('qr_scanner',C,[(rr(27,27,54,54,8),W),*[z for x,y in((40.5,40.5),(67.5,40.5),(40.5,67.5)) for z in((rr(x-6,y-6,12,12,3),C,4.4),)],(rr(60,60,6.6,6.6,1.8),C),(rr(69,69,6.6,6.6,1.8),C),(rr(69,60,6.6,6.6,1.8),S),(rr(60,69,6.6,6.6,1.8),S)])
put('rar',V,[(rr(29,30,50,16,4),C),(rr(29,46,50,16,4),W),(rr(29,62,50,16,4),B),(rc(49,28.500,11,51),A),(rr(46.500,48,16,12,3.500),S),(rr(51.500,51.500,6,5,1.500),W)])
put('ytdlp',C,[('M54 28V59M41 47L54 60L67 47',W,7.500),('M32 66V72A6 6 0 0 0 38 78H70A6 6 0 0 0 76 72V66',W,6.500)])
put('browser',B,[(c(54,54,20),W),('M34 62C22 70 24 74 34 71C48 67.500 66 57 77 46C85 38 82 34 71 38.500',A,5)])
put('alexa',B,[(c(54,56,24),W),(el(54,44.500,15.500,6.600),L),(el(54,44.500,15.500,6.600),SK,4)])
put('comfylink',N,[('M42 42C58 42 50 66 66 66',W,6),(rr(28,30,26,24,7),W),(rr(54,54,26,24,7),A),(c(41,42,4.500),N),(c(67,66,4.500),W)])
put('flightradar24',B2,[('M54 54L64 20A35.500 35.500 0 0 1 84 36Z',SK),(plane(54,56,1.45,40),W),(plane(54,56,1.45,40),W,1.6)])
# Google logos: real outline on slate, like Gmail
put('google',S,zoom(V15['google'][1],.92)); put('drive',S,zoom(V15['drive'][1],.9))
put('chrome',S,[(cut(d,c(54,54,26)),k) if d!=FULL else (c(54,54,26),k) for d,k in V112['chrome'][0]]+[(c(54,54,13.500),W),(c(54,54,9),B)])
put('find_hub',S,zoom(V14['find_hub'][1],.95)+[(c(54,54,8.6),W)])
put('assistant',B,[(c(43,46,16.500),W),(c(70.500,53,9.500),C),(c(62,72.500,8),A),(c(73.500,34.500,4.800),G)])
put('gemini',V,zoom(V112['gemini'][1][:2],1.04)+[(star4(75,33,7),A),(star4(75,33,7),A,1.500)])
put('yt_music',C,[(c(54,54,26),W),(c(54,54,17),C,4.500),*R(53,54,.62,C)])
put('yt_studio',C,[(soft(gear(54,54,27,21.500,8),1.800),W),*R(53,54,.72,C)])
# logos that were on white, too thin, or swapped for another picture
put('aliexpress',C,[('M31 41A7 7 0 0 1 38 34H70A7 7 0 0 1 77 41V50H31Z',A),(rr(29,38,50,42,9),W),('M42.500 48A11.500 11.500 0 0 0 65.500 48',C,5)])
put('capcut',S,paint(V15['capcut'][1],{S:W})); put('spotify',G,[(c(54,54,25.5),W),('M39 46.5Q55 41.5 70 49.5',G,5.6),('M41.5 55.8Q54.5 51.5 67 58.2',G,5),('M43.5 64.5Q54 61.2 64 66.5',G,4.4)])
put('dominos',B,tilt(45,[(rr(39,24,30,60,6.500),W),('M39 54V30.500A6.500 6.500 0 0 1 45.500 24H62.500A6.500 6.500 0 0 1 69 30.500V54Z',C),(c(54,39,5),W),(c(47,69,4.800),B),(c(61,69,4.800),B)]))
put('edge',B2,paint(V15['edge'][1],{B:W,T:SK}))
put('eneco',P2,[(soft('M55 37H81L78.500 46H66V50H77V58H66V62H80V71H55Z',1.9),W),(c(38,60,10.500),C),(c(51,53,8.200),P2),(c(51,53,6.600),A),(c(37,42,4.600),W),(c(46.500,32.500,3.600),A),(c(54.500,78,5),LP)])
put('eventim',S,[(d,k,2.600) for d,k,*_ in zoom(V15['eventim'][1],.9)]+zoom(V15['eventim'][1],.9))
put('hollandsnieuwe',V2,[X('hn',50,53,30,W),(c(78,63,5),A)])
put('hoogvliet',B,[(rot(text('h',54,46,34),-10,54,46),W),('M34 68Q54 82 75 65',C,7)])
put('nos',S,tr('nos',(W,C),54)); put('warframe',B2,tr('warframe',(W,),58,line=1.3)); put('opera_gx',S2,tr('opera_gx',(P,),48,line=2))
put('marktplaats',O,tr('marktplaats',(W,),44,line=1)); put('podimo',V2,tr('podimo',(W,),46)); put('polarsteps',P,tr('polarsteps',(W,),50,line=.6))
for k in('crayon','hap_van_hier','pathe_thuis','twitchcon'): N2[k]=V14[k]
put('twitchcon',P,[(tf(mk('twitch',W,46)[0],(1,0,0,1,2.6,2.6)),T),mk('twitch',W,46)])
put('prime_video',SK,[*zoom(R(54,46,1.45,W),1),('M34 68Q54 80 73 68M66.500 66.500L74 67.500L71.500 74.500',W,5)])
put('home_connect',B,[(rot(tf('M0 0Z' if 0 else soft(tr('home_connect',(W,),52)[0][0],2.2),(1,0,0,1,0,0)),0),W)])
for k,f in(('flightradar24',.8),('qr_scanner',.92),('eneco',.92),('edge',.92),('hap_van_hier',.9),('dominos',.92)): N2[k]=(N2[k][0],zoom(N2[k][1],f))
N2['prime_video']=(F(SK),[*R(53,45,1.4,W),('M34 67.500Q54 80 72 69',W,5),('M64.500 66.500L73.500 68L70.500 76.500',W,5)])
