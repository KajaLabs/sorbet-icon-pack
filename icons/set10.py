# 5.10: Amazon's own smile arrow, one drawing for both apps.
from set2 import *
N10={}
_BODY='M30.700 60.500C38.500 65.600 46 67.900 53.500 67.900C58.700 67.900 63.500 66.900 68 65C69.800 64.300 70.800 66 69.400 67.200C65 70.700 59.500 72.700 53.300 72.700C44.500 72.700 36 69 29.500 62.400C28.100 60.900 29.100 59.400 30.700 60.500Z'
_HOOK='M68 58.900C71 57.200 75.300 56.700 78.700 57.400C79.500 57.600 79.900 58.100 79.800 58.900C79.500 62.600 78.100 66.500 75.600 69.100C74.800 69.900 73.900 69.400 74.200 68.300C75 65.700 75.900 63.200 75.200 62.100C74.500 61.100 71.600 61.100 68.800 61.200C67.300 61.300 66.900 59.600 68 58.900Z'
def smile(x,y,f,col,fat=1.300):
    m=(f,0,0,f,x-54.500*f,y-65*f)
    return [z for d in(_BODY,_HOOK) for z in((tf(d,m),col),(tf(d,m),col,fat))]
import art as _a, set7
_am=_a.build(text)['amazon'] if hasattr(_a,'build') else None
N10['amazon']=(_am[0],smile(54,63.5,1,S))
N10['prime_video']=(F(B),[*R(53.2,41.5,1.15,W),*smile(54,70,.94,W)])
def library(icons):
    "The same arrow for the four automatic Amazon icons that have one. Runs on every build."
    def drop(k,layer,parts):
        s=icons[k]['shapes'][layer]; s[0]=''.join('M'+z for i,z in enumerate(s[0].split('M')[1:]) if i not in parts)
    def add(k,x,y,f,col,fat): icons[k]['shapes']=[s for s in icons[k]['shapes'] if s[0]]+[list(z) for z in smile(x,y,f,col,fat)]
    drop('amazon_appstore',2,(0,1,2)); add('amazon_appstore',54,60,.72,O,1.6)
    drop('amazon_photos',1,(1,2)); add('amazon_photos',54,72.5,.9,W,1.6)
    drop('amazon_seller',2,(0,1,2)); add('amazon_seller',54.5,59.5,.5,N,1.6)
    drop('fire_tv',0,(0,1,2)); add('fire_tv',54,70,.82,W,1.7)
