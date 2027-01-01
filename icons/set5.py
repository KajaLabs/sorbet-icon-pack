# 5.1: requested apps.
from set2 import *
def rr(x,y,w,h,r): return f'M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}A{r} {r} 0 0 1 {x+w-r} {y+h}H{x+r}A{r} {r} 0 0 1 {x} {y+h-r}V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z'
N5={}
# Headroom: a white panel with a pulse line, an amber tile and a pale blue one
N5['headroom']=(F(N),[(rr(28,30,31.5,48,6),W),(rr(63.5,30,16.5,27.5,5),A),(rr(63.5,61.5,16.5,16.5,5),'#C6D4FF'),
 ('M34 57H37.500L41.500 43.500L46.500 64.500L50 55H53.500',N,4.6)])
