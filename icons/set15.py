# 5.17: the most installed apps on Google Play and the biggest social media, from their real logos
from set2 import *
from set12 import _fit,_d
from set13 import DARK,SOFT,NAVY
import logos15
from fontTools.pens.boundsPen import BoundsPen
from fontTools.svgLib.path import parse_path
from shapely.geometry import Polygon,box
_F=F
F=lambda t,*b:[*_F(t),*b]
M=logos15.M; N15={}; YELLOW='#FFD97F'; INDIGO='#7658BE'; WHAT='#8AA3F7'
def _bb(d): p=BoundsPen(None); parse_path(d,p); return p.bounds
def fitall(parts,w,x=54,y=54):   # several layers in one frame, set by the first
    a,b,q,e=_bb(M[parts[0][0]]); s=w/(q-a); m=(s,0,0,s,x-(a+q)/2*s,y-(b+e)/2*s)
    return [(tf(M[k],m),*r) for k,*r in parts]
one=lambda k,tile,w,x=54,y=54,col=W: N15.__setitem__(k,(F(tile),fitall([(k,col)],w,x,y)))
# social media
_a,_b,_q,_e=_bb(M['facebook']); _s=.64; N15['facebook']=(F(N),[(tf(M['facebook'],(_s,0,0,_s,54.500-(_a+_q)/2*_s,91-_e*_s)),W)])
one('wechat',G,54); one('kwai',O,46); one('threads',DARK,43); one('quora',C2,48,55,55); one('viber',V2,47); one('line',G,52,54,55.5); one('imo',NAVY,54)
N15['snapchat']=(F(YELLOW),fitall([('snap_out',DARK),('snap_in',W)],52))
_w=fitall([('weibo',C2),('weibo_eye',W),('weibo_pupil',DARK),('weibo_waves',O)],47,50,58); N15['weibo']=(F(YELLOW),_w)
N15['qq']=(F(SK),fitall([('qq',DARK),('qq_white',W),('qq_red',C),('qq_yellow',A)],47))
# apps
one('uc_browser',O,53); one('phonepe',INDIGO,32); one('shein',DARK,30); one('temu',O,56); one('zoom',B2,57); one('dropbox',N,50); one('canva',V,58,54,54)
one('flipkart',YELLOW,54,53,54,'#4A63B5')
N15['picsart']=(F('#C274DB',('M108 0V108H92C96 70 74 44 34 40C20 38 8 30 0 18V0Z','#5FC3E8')),fitall([('picsart',W)],31))
N15['canva']=(F(V,('M0 74C30 60 78 92 108 72V108H0Z',SK)),N15['canva'][1])
N15['mx_player']=(F(N),[(c(54,54,27),W),*R(56,54,1.12,N)])
N15['truecaller']=(F('#5F7FF0',('M66 0H108V108H50C50 72 58 34 66 0Z',SK)),[(tf('M0 0H31A5 5 0 0 1 36 5.500C35 18 32 28 27 33L4 25Z',(1,0,0,1,47,37)),'#5F7FF0'),*fitall([('truecaller',W)],47)])
# Word and Excel: the stacked colour blocks of the real icons, the letter on a badge
_r=lambda x,y,w,h,r:box(x+r,y+r,x+w-r,y+h-r).buffer(r)
_doc=_r(37,26,45,54,9); _in=lambda s:_d(_doc.intersection(s))
def office(k,tile,letter,blocks,badge):   # brand colour behind, pale blocks so the page stays light
    N15[k]=(_F(tile),zoom([(_d(_doc),blocks[0]),*blocks[1:],(rr(26,48,29.500,29.500,7),badge),*fitall([(letter,W)],17.500 if letter=='word_w' else 14.500,40.750,62.750)],.92,.2,.6))
office('microsoft_word',B,'word_w',['#94D0F8',(_in(_r(37,10,45,52,8).union(box(37,10,60,62))),'#C6E8FC'),(_in(_r(37,10,45,34,8).union(box(37,10,60,44))),W)],'#2F6FC0')
office('microsoft_excel',G,'excel_x',['#A3DAB6',(_in(_r(20,10,39.500,52,8)),'#CBEBD3'),(_in(box(0,0,108,44)),W),(_in(_r(59.500,10,40,34,7)),'#E3F3BE')],'#3A8C64')
# OneDrive: the cloud with its folds
_c=M['cloud']; a_,b_,q_,e_=_bb(_c); _k=58/(q_-a_); cl=tf(_c,(_k,0,0,_k,54-(a_+q_)/2*_k,54-(b_+e_)/2*_k))
def P_(d,k=24):
    from set11 import _poly
    return _poly(d)
_cp=P_(cl).buffer(0); f_=lambda d: _d(_cp.intersection(P_(d).buffer(0)))
N15['microsoft_onedrive']=(F(B2),[(cl,'#D3E9FA'),(f_('M20 20H60C46 34 45 44 39 52C34 59 28 62 20 63Z'),'#A5D3F5'),(f_('M34 80C44 79 50 71 55 63C61 52 73 47 92 50V90H34Z'),W)])
# Copilot: two leaves, softened colours on the dark blue
_o=M['copilot']; a_,b_,q_,e_=_bb(_o); _k=54/(q_-a_); co=P_(tf(_o,(_k,0,0,_k,54-(a_+q_)/2*_k,54-(b_+e_)/2*_k))).buffer(0)
g_=lambda *p:_d(co.intersection(Polygon(p)))
N15['microsoft_365_copilot']=(F(DARK),[(g_((0,0),(80.500,0),(66,38.500),(43,69.500),(20,100),(0,100)),SOFT[B]),(g_((0,54),(50,54),(43.500,69.500),(20,100),(0,100)),SOFT[G]),
 (g_((66,38.500),(80.500,0),(108,0),(108,108),(20,108),(43,69.500)),SOFT[P]),(g_((43,69.500),(47.100,64),(108,64),(108,108),(20,108)),SOFT[O])])
# Duolingo: the owl's face
N15['duolingo']=(F(G),[('M28 32C28 27 33 27 36 30C40 34 46 36 54 36C62 36 68 34 72 30C75 27 80 27 80 32V58C80 72 69 80 54 80C39 80 28 72 28 58Z','#9BDDB4'),(rr(31,38,22,25,10.500),W),(rr(55,38,22,25,10.500),W),(rr(39,44,10,14,5),DARK),(rr(59,44,10,14,5),DARK),(c(46.300,47.500,2),W),(c(66.300,47.500,2),W),('M54 57.500C58.500 57.500 62.500 60 62.500 63C62.500 66.500 57 71.500 54 71.500C51 71.500 45.500 66.500 45.500 63C45.500 60 49.500 57.500 54 57.500Z',A)])
# Mercado Libre: the handshake
N15['mercado_libre']=(F(YELLOW),fitall([('ml_all',W),('ml_navy','#4A5596')],60))
# Amazon Shopping: the cardboard box with its blue tape, one corner folded over
import set10
_x0,_x1,_y0,_y1=42.200,65.800,27.500,39
N15['amazon']=(_F(A),[(f'M{_x0} 0H{_x1}V{_y0}L{_x1-11.500} {_y1}H{_x0+2.500}A2.500 2.500 0 0 1 {_x0} {_y1-2.500}Z',B),
 (f'M{_x1} {_y0}L{_x1-11.500} {_y1}V{_y0+2.500}A2.500 2.500 0 0 1 {_x1-9} {_y0}Z','#A5DCFB'),*set10.smile(54,62.500,1.040,S)])
