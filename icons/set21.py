# 5.27: ULTIMEA, redrawn from the real logo's measurements
from set2 import *
import math
def _round(p,r): # a closed shape with straight and curved sides: every corner softened by r. p: points, or (x,y,'A',radius,sweep) to arrive by an arc
    n=len(p); out=''
    for i,q in enumerate(p):
        a,b=p[i-1],p[(i+1)%n]; L=lambda u,v:math.hypot(u[0]-v[0],u[1]-v[1])
        arc_in=len(q)>2; arc_out=len(b)>2
        if arc_in or arc_out: # a curve starts or ends here, smoothly
            out+=(f'A{q[3]-.02:.2f} {q[3]-.02:.2f} 0 0 {q[4]} ' if arc_in else 'L' if out else 'M')+f'{q[0]:.2f} {q[1]:.2f}'; continue
        u=[(a[j]-q[j])/L(a,q) for j in(0,1)]; v=[(b[j]-q[j])/L(b,q) for j in(0,1)]
        t=r/math.tan(math.acos(u[0]*v[0]+u[1]*v[1])/2); s=1 if u[0]*v[1]-u[1]*v[0]<0 else 0
        out+=('L' if out else 'M')+f'{q[0]+u[0]*t:.2f} {q[1]+u[1]*t:.2f}A{r} {r} 0 0 {s} {q[0]+v[0]*t:.2f} {q[1]+v[1]*t:.2f}'
    return out+'Z'
def ultimea(w=46,r=1.3,y=54.3):
    k=w/324; X=lambda x:54+(x-288)*k; Y=lambda v:y+(v-290)*k; P=lambda a,b,*z:(X(a),Y(b),*z)
    u=[P(126,146),P(197,217),P(197,300),P(379,300,'A',91*k,0),P(379,217),P(450,146),P(450,300),P(126,300,'A',162*k,1)]
    t=[P(157,117),P(418,117),P(287.5,247.5)]
    return F('#8670D4'),[(_round(u,r),W),(_round(t,r),W)]
ULTIMEA=ultimea()
