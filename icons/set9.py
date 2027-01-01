# 5.9: after looking at the whole pack together.
from set2 import *
N9={}
def move(d,f,x0,y0,x,y,fy=None): return tf(d,(f,0,0,fy or f,x-x0*f,y-y0*(fy or f)))
# DHL: today's logo, the split D between speed lines
_d=lambda p: move(p,.07,600,277,54,54)
_D=[_d('M368 100H820C895 100 942 145 942 195C942 212 938 225 930 237L879 308H700C686 308 683 300 690 290L736 224C743 214 740 208 728 208H290Z'),
    _d('M407 247H605C617 247 619 251 613 260L564 330C557 340 560 347 574 347H850C800 410 725 454 645 454H258Z')]
_S=[_d(p) for p in('M-300 247H358L328 291H-300Z','M-300 329H299L269 373H-300Z','M-300 411H240L210 454H-300Z','M970 247H1500V291H939Z','M911 329H1500V373H880Z','M852 411H1500V454H821Z')]
N9['my_dhl']=(F(A),[*[(p,C2) for p in _S],*[z for p in _D for z in((p,C2),(p,C2,1.2))]])
# Epic Games: the shield with a bigger EPIC in straight letters, without the tiny second word
_y,_h,_t=36.5,26,3.7
_bar=lambda x,y,w,h: (rr(x,y,w,h,.55),S)
_epic=[_bar(37.4,_y,_t,_h),_bar(37.4,_y,8,_t),_bar(37.4,_y+11,7.2,_t),_bar(37.4,_y+_h-_t,8,_t),
 (rr(47.1,_y,8.9,15.6,1.7),S),(rr(47.1+_t,_y+_t,8.9-2*_t,15.6-2*_t,.4),W),_bar(47.1,_y,_t,_h),
 _bar(57.9,_y,_t,_h),
 (rr(63.5,_y,8.7,_h,1.7),S),(rr(63.5+_t,_y+_t,8.7-2*_t,_h-2*_t,.4),W),(rc(63.5+_t,_y+9.2,6,_h-18.4),W)]
N9['epic_games']=(F(S),[('M36 29H72A3.500 3.500 0 0 1 75.500 32.500V67.500C75.500 70 74.500 71.500 72 72.500L54 79.500L36 72.500C33.500 71.500 32.500 70 32.500 67.500V32.500A3.500 3.500 0 0 1 36 29Z',W),
 *_epic,('M47.500 69.800H60.500L54 72.900Z',S)])
# Teletekst filling the whole icon: the page is the tile, everything lines up left and right
_p=dict(C='#F58E92',B='#7DB4E6',K='#A9D8F2',A='#F7D3A2',G='#93CBAA')
N9['teletekst']=(F('#454C73'),[('M30 46.500V34H38.500V46.500',W,3.600),(rc(44,34,7.500,12.500),_p['C'],3.600),('M65 34H57V40.200H65V46.500H57',W,3.600),
 (rr(70.500,32.200,10.700,6,.6),_p['B']),(rr(70.500,42.300,10.700,6,.6),_p['B']),
 ('M30.500 57H64M30.500 66H59',_p['K'],4.400),('M73.500 57H79M73.500 66H79',_p['A'],4.400),
 *[(c(x,77,3.300),_p[k]) for x,k in((33.500,'C'),(47.200,'G'),(60.800,'A'),(74.500,'K'))]])
# Steam Link: the same navy as Steam, one brand
import set8
N9['steam_link']=(F(set8.STEAM),paint(set8.N8['steam_link'][1],{S:set8.STEAM}))
# NOS: the same dark blue as Teletekst, one brand
N9['nos']=(F('#454C73'),N2['nos'][1])
# Discord: a pastel of its own blue-purple (#5865F2), no longer the purple of Twitch
import set6
BLURPLE='#7C87F2'
N9['discord']=(F(BLURPLE),paint(set6.N6['discord'][1],{V:BLURPLE}))
