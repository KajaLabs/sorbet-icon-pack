# 5.26: Maps with Google's colours in the right amounts, McDonald's with the real arches, Shazam without the circle
from set2 import *
from set12 import _d
import math,re
from shapely.geometry import Point,Polygon,box
from shapely.ops import unary_union as U
RED,BLUE,GRN,YEL='#F28B90','#6BBBEE','#8CCBA8','#FFD09C'
def _pin(old): # the outline of the pin as it was: its four parts put together again, hole included
    g=[]
    for d,*_ in old: g+=[Polygon([tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',z)]).buffer(0) for z in d.split('M') if len(z)>20]
    return U(g).buffer(.25,16).buffer(-.25,16)
def _wedge(a,b,cx=54,cy=46,R=90): # clockwise from straight up
    n=40; return Polygon([(cx,cy)]+[(cx+R*math.sin(math.radians(a+(b-a)*i/n)),cy-R*math.cos(math.radians(a+(b-a)*i/n))) for i in range(n+1)])
# Google's four colours, each as large as in the real icon (measured clockwise from straight up)
def maps(old): pin=_pin(old); return F('#454C73'),[(_d(pin.intersection(_wedge(a,b))),k) for a,b,k in((-25,75,BLUE),(75,212,GRN),(212,262,YEL),(262,335,RED))]
_M='M17.243 3.006c2.066 0 3.742 8.714 3.742 19.478H24c0-11.588-3.042-20.968-6.766-20.968-2.127 0-4.007 2.81-5.248 7.227-1.241-4.416-3.121-7.227-5.231-7.227C3.031 1.516 0 10.888 0 22.476h3.014c0-10.763 1.658-19.47 3.724-19.47 2.066 0 3.741 8.05 3.741 17.98h2.997c0-9.93 1.684-17.98 3.75-17.98Z' # the real arches
def _arches(w,y): k=w/24; d=tf(_M,(k,0,0,k,54-12*k,y-12*k)); return [(d,'#FFD97F'),(d,'#FFD97F',1.6)]
MCD=(F('#EC676C'),_arches(50,54))
_Z='M9.872 16.736c-1.287 0-2.573-.426-3.561-1.281-1.214-1.049-1.934-2.479-2.029-4.024-.09-1.499.42-2.944 1.436-4.067C6.86 6.101 8.907 4.139 8.993 4.055c.555-.532 1.435-.511 1.966.045.53.557.512 1.439-.044 1.971-.021.02-2.061 1.976-3.137 3.164-.508.564-.764 1.283-.719 2.027.049.789.428 1.529 1.07 2.086.844.73 2.51.891 3.553-.043.619-.559 1.372-1.377 1.38-1.386.52-.567 1.4-.603 1.965-.081.565.52.603 1.402.083 1.969-.035.035-.852.924-1.572 1.572-1.005.902-2.336 1.357-3.666 1.357'
_Z2='M18.282 16.637c-1.143 1.262-3.189 3.225-3.276 3.309-.27.256-.615.385-.96.385-.368 0-.732-.145-1.006-.43-.531-.559-.512-1.439.044-1.971.021-.02 2.063-1.977 3.137-3.166.508-.563.764-1.283.719-2.027-.048-.789-.428-1.529-1.07-2.084-.844-.73-2.51-.893-3.552.044-.621.556-1.373 1.376-1.38 1.384-.521.566-1.399.604-1.966.084-.564-.521-.604-1.404-.082-1.971.034-.037.85-.926 1.571-1.573 1.979-1.778 5.221-1.813 7.227-.077 1.214 1.051 1.935 2.48 2.028 4.025.092 1.497-.419 2.945-1.434 4.068' # the two halves of the real S, without the circle
def shazam(h=48): k=h/16; return F('#33ACF0'),[(tf(z,(k,0,0,k,54-12*k,54-12*k)),W) for z in(_Z,_Z2)]
SHAZAM=shazam()
