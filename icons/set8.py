# 5.8: change requests, drawn after looking at the real icons.
from set2 import *
N8={}
# Game Assistant: the green hexagon with its three lines, on dark
_hex=po(*[v for i in range(6) for v in at(54,54,23.5,-90+60*i)])
LIME='#97DB82'
N8['game_assistant']=(F(S2),[(_hex,LIME),(_hex,LIME,9),('M54 54V39M54 54L41 61.500M54 54L67 61.500',S2,6)])
# MedGemak: the same drawing with a softer pink
_m=N2.get('medgemak')
import set3
_m=set3.N3['medgemak']; N8['medgemak']=(_m[0],paint(_m[1],{P:'#F49BB9'}))
# QR Scanner: a fuller code inside scanner corners
_q=[]
for x,y in((36.500,36.500),(57.500,36.500),(36.500,57.500)): _q+=[(rr(x+1.6,y+1.6,10.8,10.8,2),W,3.200),(rr(x+4.8,y+4.8,4.4,4.4,1),W)]
_q+=[(rr(x,y,4.2,4.2,1),W) for x,y in((51.900,36),(51.900,45),(36,52),(45.500,52),(52,53),(58.500,57.500),(67.300,57.500),(62.900,62),(58.500,67.300),(67.300,67.300),(51.900,62),(51.900,69),(67.300,52))]
N8['qr_scanner']=(F(T3),[*_q,('M27 39V33A6 6 0 0 1 33 27H39M69 27H75A6 6 0 0 1 81 33V39M81 69V75A6 6 0 0 1 75 81H69M39 81H33A6 6 0 0 1 27 75V69',A,4.500)])
# Steam: its own navy blue
STEAM='#41609F'
N8['steam']=(F(STEAM),set3.N3['steam'][1])
# Steam Link: the controller from its logo, with the two big round pads
_f=.415; _pad=lambda d: tf(d,(_f,0,0,_f,54-460*_f,62-480*_f))
N8['steam_link']=(F(S),[(_pad('M413 432H507C514 432 518 436 520 443L529 495C532 515 526 528 514 528C506 528 501 523 498 516L492 504C490 500 487 498 483 498H437C433 498 430 500 428 504L422 516C419 523 414 528 406 528C394 528 388 515 391 495L400 443C402 436 406 432 413 432Z'),W),
 (_pad(c(426,460,17.5)),S),(_pad(c(494,460,17.5)),S),(arc(54,42,8,-145,-35),T,4.200),(arc(54,42,16,-140,-40),T,4.200)])
# Teletekst: a dark page with the NOS header, cyan lines, yellow page numbers and the four colour keys
_nos=[('M29.500 44.500V34H36.500V44.500',W,3),(rc(41,34,6,10.5),C,3),('M58 34H51.500V39.200H58V44.500H51.500',W,3)]
_nos=[(d,k,w) for d,k,w in _nos]
N8['teletekst']=(F(S),[(rr(23,27,62,54,6.5),'#23263F'),*_nos,(rc(62.500,32.500,18,5),B),(rc(62.500,41,18,5),B),
 ('M29.500 53.500H64M29.500 62H60',SK,4),('M73 53.500H78.500M73 62H78.500',A,4),*[(c(x,72.500,2.900),k) for x,k in((32,C),(46.700,G),(61.300,A),(76,SK))]])
# Room around the drawing
for k,f,y in(('game_assistant',.92,0),('qr_scanner',.92,0),('steam_link',.88,-1),('teletekst',.93,0)): N8[k]=(N8[k][0],zoom(N8[k][1],f,0,y))
