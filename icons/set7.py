# 5.6: change requests, with brand colours checked against the real icons.
from set2 import *
N7={}
def slant(d,k=.2,y=54): return tf(d,(1,0,-k,1,k*y,0))
NAVY,PINE='#4A4F86','#3F8468'
# hollandsnieuwe: white, with the logo's navy, orange and purple, and room between the letters
N7['hollandsnieuwe']=(F(W),[X('h',37.5,52,29,NAVY),X('n',62,56,21,O),(c(78.5,63.2,3.4),V2)])
# Liseberg: a flowing L in dark green on the park's pink
N7['liseberg']=(F('#FFD3DE'),[('M67 42C70 33 62 28.500 55.500 33C48.500 38 50.500 50 47.500 60C45.500 67 40.500 73 35 72.500C30.500 72 31.500 66 37 66C46 66 54 77.500 64 76C70.500 75 74.500 70.500 76 65.500',PINE,7.5)])
# MijnDELTA: only the three curves, centred
N7['mijn_delta']=(F(B2),[(tf(d,(1.2,0,0,1.2,54-42*1.2,54-52.75*1.2)),W,7.4) for d in('M28 71C28 55 34.500 42.500 45 34.500','M38.500 71C38.500 59.500 43 50.500 50.500 44.500','M49 71C49 63.500 51.500 58 56 54')])
# Prime Video: play mark and smile share one centre line and one width
N7['prime_video']=(F(B),[*R(53.2,43.5,1.2,W),('M33.500 65.500C44 76.500 62 77 73 67.500',W,5.5),('M66.500 65.500L74.500 66L73.300 73.500',W,4.8)])
# Rabobank: the slanted white lettering on blue
_w=[(slant(X('Rabo',54,54,19,W,57)[0]),W)]
N7['rabobank']=(F(N),[*_w,(_w[0][0],W,.8)])
# RAR: red, blue and green books, orange strap, yellow labels, white buckle
N7['rar']=(F(W),[(rr(28,29,52,17.5,4),C),(rr(28,45.5,52,17,2),N),(rr(28,61.5,52,17.5,4),G),('M35 33.500V41M35 50.200V57.700M35 66.500V74',A,3.6),
 (rc(50,27,13,54),O),(rr(47,46,19,16,4),W),(rr(53.5,50.5,6,7,2),O)])
# YouTube: smaller triangle
N7['youtube']=(F(C),[(rr(28,36.5,52,35,11.5),W),*R(53.2,54,.62,C)])
