# Approved for 3.0: second half of the pack in the BerichtenBox style. Replaces drawings of the same name.
import set2
from set2 import *
N3={}
def put(k,tile,L): N3[k]=(F(tile),L)
def bold(k,w,size=None):
    "Same logo, same outline, heavier and with round corners."
    b,g=V112[k]; g=zoom(g,size) if size else list(g); N3[k]=(b,[z for x in g for z in ([x,(x[0],x[1],w)] if len(x)==2 else [(x[0],x[1],x[2]+w)])])
# objects
# 9292 keeps its edge-to-edge drawing from 2.0: as a disc on a tile it looked like an unsupported app.
put('authenticator',B,[('M42 48V40A12 12 0 0 1 66 40V48',A,7),(rr(31,45,46,35,8),W),(c(54,57.5,5.4),B),('M44 73.500A10 9 0 0 1 64 73.500Z',B)])
jk=[x if x[1]!=W or i!=8 else (x[0],PE,*x[2:]) for i,x in enumerate(V112['balatro'][1])]
put('balatro',B2,[*tilt(-14,[(rr(28,30,38,50,5),C)]),*tilt(8,[(rr(35,26,42,56,6),W)]),*zoom(jk,.58,2.5,.5)])
put('clock',B2,[(c(54,54,26),W),('M54 54L43 47.500',S,6),('M54 54L66 41',S,6),(c(54,54,4.200),C)])
put('clone_phone',T,[(rr(29,27,27,44,6.500),T3),(rr(45,36,32,46,7),W),('M53 59H68M62 52.500L68.500 59L62 65.500',C,5)])
put('contacts',A,[(rr(70,36,12,11,3),C),(rr(70,49,12,11,3),T),(rr(70,62,12,11,3),B),(rr(29,28,47,52,7),W),(c(52.500,47,7.500),O),('M39 69A13.500 12 0 0 1 66 69Z',O),('M39 69A13.500 12 0 0 1 66 69Z',O,2)])
put('giphy',S,[('M38 31H58L73 46V77H38Z',W),*zoom(V112['giphy'][1],.86)])
put('google_tv',S,[(cut(rc(0,0,54,52),rr(25,31,58,40,8)),B),(cut(rc(54,0,54,52),rr(25,31,58,40,8)),C),(cut(rc(54,52,54,54),rr(25,31,58,40,8)),A),(cut(rc(0,52,54,54),rr(25,31,58,40,8)),G),(rr(33,38.500,42,25,3.500),W),*R(52.500,51,.62,S),('M43 79H65',W,5.500)])
put('google_home',SK,[(po(54,35,75,54,75,76,33,76,33,54),W),(po(54,35,75,54,75,76,33,76,33,54),W,6),('M29.500 53.500L54 32L78.500 53.500',C,8.500),('M47.500 79V68.500A6.500 6.500 0 0 1 60.500 68.500V79Z',A)])
put('hearth',C2,[('M28 80V54A26 26 0 0 1 80 54V80Z',W),('M39 80V55A15 15 0 0 1 69 55V80Z',C2),('M54 50C64 60 65 64 64 69A10 10 0 0 1 44 69C44 63 48 62 49.500 57Q52 58.500 54 50Z',A),('M28 80H80',W,5)])
put('jlab',SK,[('M33 58V53A21 21 0 0 1 75 53V58',W,7),(rr(26.500,54,15,25,6.500),W),(rr(66.500,54,15,25,6.500),W),(rr(37,58,6.500,17,3.200),A),(rr(64.500,58,6.500,17,3.200),A)])
put('love_counter',P,[(heart(54,55.500,2.500),W),('M54 45V55.500L61.500 60.500',P,5.500)])
put('medgemak',T3,[(c(54.500,55,22.500),W),(c(54.500,49.500,6.600),T3),('M42.500 68A12 10.500 0 0 1 66.500 68Z',T3),('M42.500 68A12 10.500 0 0 1 66.500 68Z',T3,1.500),*[z for x,y,q in((38,35.500,6.800),(77,45.500,5.800),(35.500,72,6.400)) for z in((c(x,y,q+2.600),T3),(c(x,y,q),P))]])
put('native_camera',A,[(rr(43,30,22,14,4.500),S),(rr(26,37,56,41,8),S),(c(54,57.500,14.500),W),(c(54,57.500,9.500),B),(c(50.500,54,2.800),W),(c(74,45.500,2.800),C)])
put('nextenergy',V2,[('M35 35V73',T,8),('M47.700 43V65',O,8),('M60.300 53V55.500',W,8),('M73 35V73',A,8)])
put('notes',O,tilt(-6,[(rr(30,28,42,52,6.500),W),('M39 41H62M39 51H62M39 61H51',L,5)])+[(rot(rr(64,45,9,30,1.500),35,68,62),A),(rot(rr(64,42,9,7,2.500),35,68,62),P),(rot(po(64.500,74,72.500,74,68.500,83),35,68,62),S)])
put('plum_widgets',LP,[(c(54,58,23),V2),('M54 37Q55 30 60 27',S,4.500),('M59 35Q64 25 76 28Q73 38 59 35Z',G),(heart(54,60,1.250),W)])
put('rabobank',N,[(c(54,54,26),W),(c(54,45.500,7.500),O),('M39.500 70A14.500 13.500 0 0 1 68.500 70Z',O),('M39.500 70A14.500 13.500 0 0 1 68.500 70Z',O,2)])
put('rewards',B,[('M41 37H31Q31 53 44 54M67 37H77Q77 53 64 54',W,5.500),('M39 30H69V46A15 16 0 0 1 39 46Z',W),('M39 30H69V46A15 16 0 0 1 39 46Z',W,3),(rc(50.500,59,7,13),W),(rr(40,70,28,9.500,3.500),W),(star(54,44,8.500,3.900),A)])
put('settings',V,[(soft(gear(54,54,28,21.500,8),2),W),(c(54,54,10.500),V2)])
put('sound_connect',N,[(c(43.500,65,15.500),O),*R(60,45,1.500,W)])
put('steam',T3,[(d:=mk('steam',W,51)),(d[0],W,.5)])
put('steam_link',S,[*zoom(V112['steam_link'][1],.92)])
put('team_coach',V2,[(hexp(26),W),(hexp(26),W,3),(star(54,54,14,6.300),A),(star(54,54,14,6.300),A,2)]) if 0 else None
hx=lambda r:po(*[v for i in range(6) for v in at(54,54,r,-90+60*i)])
put('team_coach',V2,[(hx(25),W),(hx(25),W,5),(star(54,54,13.500,6.300),A),(star(54,54,13.500,6.300),A,2.500)])
put('teams',V,[(c(70,41,6.500),LP),(rr(59,50,22,24,8),LP),(c(54,37.500,8),W),(rr(40,48,27,32,9),W),(rr(26,48,26,26,6),V2),X('T',39,61,13,W)])
put('ai_translate',C,[(c(67,42,13.500),S),wen(67,42,W,.8)[:2]+(3.600,),(c(45,62,18),W),X('A',45,62,18,C)])
put('wawawawa',T,[*[(c(*at(56,51,17,a),9.500),W) for a in range(0,360,45)],(c(56,51,18),W),(c(35.500,75,4),W),(c(29,80.500,2.400),W),*zoom([('M42 52H68L68.500 62Q68.500 69 62 69H48Q41.500 69 41.500 62Z',T3),('M39 45Q38 38 46 37Q50 31 58 35Q71 34 71.500 45V53A3 3 0 0 1 65.500 53V51A2.600 2.600 0 0 0 60.300 51V58.500A3 3 0 0 1 54.300 58.500V52A2.400 2.400 0 0 0 49.500 52V55A2.900 2.900 0 0 1 43.700 55V51Q39 50 39 45Z',A)],.88,.8,-.6)])
put('weather',B,[(c(64,42,13.500),A),(c(43,60,12.500),W),(c(57,54,14.500),W),(c(69,63,9.700),W),(rr(31,56,48,16.700,8.300),W),('M44 63.500H60',L,5)])
put('mind_space',V,V112['mind_space'][1][:-1]+[(star4(54,54,17),A)]); N3['mind_space']=(N3['mind_space'][0],zoom(N3['mind_space'][1],.92))
put('gmail',S,[(rc(37,42,34,33),W),*V112['gmail'][1]])
put('listonic',G,zoom(V112['listonic'][1],.92)); put('liseberg',G,zoom(V112['liseberg'][1],.92))
put('reddit',O,[x if i not in(7,8) else (x[0],S,*x[2:]) for i,x in enumerate(V112['reddit'][1])])
put('npo_start',S,zoom(V112['npo_start'][1],.94)); put('zekur',T2,[('M37 35H70L38 73H72',W,10)])
put('phone_manager',T,[(shield(54,54,1.02),W),(shield(54,54,1.02),W,3),('M43.500 54L51 61.500L65.500 46.500',T2,6.500)])
put('bitwarden',B,[(shield(54,54,1.02),W),(shield(54,54,1.02),W,4),(half(54,54,1.02),L)])
put('mcdonalds',C,[(x[0],x[1],x[2]*1.12) if len(x)>2 else x for x in zoom(V112['mcdonalds'][1],.92)])
put('overstap',N,[(x[0],x[1],x[2]*1.12) if len(x)>2 else x for x in V112['overstap'][1]])
put('klarna',LP,[(d:=(V112['klarna'][1][0][0],S)),(d[0],S,1.500)])
# logos: same outline, heavier and rounder
for k,w,z in(('authy',1.6,.96),('battlenet',1.8,.94),('bluesky',2,.88),('brave',1,.96),('bol',.35,.95),('chatgpt',1.5,.96),('claude',1.6,.94),('deviantart',1.8,.92),('digid',.5,.95),('discord',1.4,.92),
    ('epic_games',.6,.96),('fedex',.8,.94),('filmstaden',1.4,.94),('grok',1.4,.88),('linkedin',1.6,.95),('messenger',.8,.94),('ns',1.2,.96),('pinterest',.8,.95),('rednote',.4,.96),('shazam',1.2,.94),
    ('shop',.7,.95),('skyshowtime',.25,.96),('telegram',0,.88),('thuisbezorgd',0,.92),('tumblr',2,.94),('twitch',1,.96),('ultimea',1.4,.96),('x',1.8,.98),('yr',1.6,.94),('ovpay',0,.9),('pathe',0,.92),('phone',0,.92)):
    if w: bold(k,w,z)
    else: N3[k]=(V112[k][0],zoom(V112[k][1],z))
KEEP='berichtenbox amazon jumbo instagram picnic paypal netflix postnl'.split()   # named favourites
