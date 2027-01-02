# 5.33: Files by Google and OnePlus's My Files, from the real icons
from set2 import *
K='#454C73'
def files(k=.272,cx=150,cy=150,bg=K,cols=('#8CCBA8','#FFD09C','#F28B90','#6BBBEE')):
    # measured on the 300 px store picture: a page with its corner folded over
    g,y,r,b=cols;
    def P(s): # letters stay, number pairs are scaled
        o=[]
        for t in s.split():
            if t.isalpha(): o.append(t)
            else: a,c=t.split(','); o.append(f'{54+(float(a)-cx)*k:.2f},{54+(float(c)-cy)*k:.2f}')
        return ' '.join(o)
    return F(bg),[
      (P('M 150,68 L 237,68 Q 253,68 253,84 L 253,216 Q 253,232 237,232 L 63,232 Q 47,232 47,216 L 47,170 Z'),b),
      (P('M 47,170 L 150,68 L 150,154 Q 150,170 134,170 Z'),r),
      (P('M 131,87 L 63,87 Q 47,87 47,103 L 47,170 Z'),g),
      (P('M 150,68 L 47,170 L 111,151 Q 126,146 131,131 Z'),y)]
def my_files(bg='#6C8CF5',back='#4468D6',front='#8ADAFF',paper=W,dy=0):
    k=54/223; q=lambda x,y:f'{54+(x-151)*k:.2f},{54+(y-157)*k+dy:.2f}'
    B=f'M{q(53,165)}L{q(53,82)}Q{q(53,64)} {q(71,64)}L{q(122,64)}Q{q(131,64)} {q(138,70)}L{q(147,77)}Q{q(151,80)} {q(158,80)}L{q(231,80)}Q{q(249,80)} {q(249,98)}L{q(249,165)}Z'
    A=f'M{q(68,165)}L{q(68,113)}Q{q(68,101)} {q(80,101)}L{q(222,101)}Q{q(234,101)} {q(234,113)}L{q(234,165)}Z'
    V=f'M{q(58,130)}L{q(244,130)}Q{q(265,130)} {q(262,151)}L{q(251,232)}Q{q(248,250)} {q(230,250)}L{q(72,250)}Q{q(54,250)} {q(51,232)}L{q(40,151)}Q{q(37,130)} {q(58,130)}Z'
    return F(bg),[(B,back),(A,paper),(V,front)]
FILES,MY_FILES=files(),my_files()
