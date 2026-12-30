"""Reconstruct Fig. 13.4.2 from the MESH2DG lines and connectivity in Boxes 13.4.1–2."""
from pathlib import Path
import math
from itertools import pairwise
lines=[(0,0,3,0),(0,.5,3.01921,.19509),(0,1,3.07612,.38268),(0,1.5,3.16853,.55557),
       (0,2,3.29289,.7071),(1,2,3.44443,.83147),(2,2,3.61732,.92388),(3,2,3.80491,.98078),(4,2,4,1)]
def mesh(order):
    pts={}
    for j,(x,y,u,v) in enumerate(lines[::3-order]):
        n=4*order
        # Positions along each segment follow the printed schematic.
        scale=[0,.6,1.2,1.675,2.15,2.425,2.7,2.85,3][::3-order]
        for i in range(n+1):
            t=scale[i]/3
            pts[1+j*(n+1)+i]=((x+(u-x)*t)*2.38,(y+(v-y)*t)*2.22)
    return pts
def xy(pt):return '(%.4f,%.4f)'%tuple(pt)
def mean(*items):return [sum(col)/len(items) for col in zip(*items)]
def make(order,tri,offset,letter):
    pts=mesh(order)
    out=[r'\begin{scope}[yshift=%gcm]'%offset]
    edge=set()
    n=4*order+1
    labels=[]
    for j in range(4):
        for i in range(4):
            a=1+order*(j*n+i);b=a+order;c=b+n*order;d=c-order
            elems=([(a,b,c),(a,c,d)] if j<2 else [(a,b,d),(b,c,d)]) if tri else [(a,b,c,d)]
            for k,e in enumerate(elems):
                index=(4*j+i)*len(elems)+k+1
                coords=[pts[h] for h in e]
                for u,v in pairwise(e+(e[0],)):
                    edge.add(tuple(sorted((u,v))))
                if tri and index not in ({1,2,3,4,6,9,10,11,12,13,17,18,19,20,21,25,26,32} if order==1 else {1,2,3,4,9,10,11,12,14,17,18,19,25,26}):continue
                if not tri and index not in (set(range(1,17)) if order==1 else {1,2,5,6,7,9,10,13,14}):continue
                x,y=mean(*coords)
                if order==2 and not tri:x-=.25;y+=.13
                if order==2 and not tri and index==1:y+=.26
                if not tri and index==14:y-=.10
                if (index==32 if tri else index==16):
                    labels.append(r'\draw[Guide] %s -- (10.12,1.99) node[num]{%d};'%(xy((x,y)),index))
                else: labels.append(r'\node[num] at %s{%d};'%(xy((x,y)),index))
    out+=[r'\draw[axis](0,0)--(10.26,0)node[right]{$x$};',r'\draw[axis](0,0)--(0,4.83)node[above left]{$y$};']
    for lo,hi in sorted(edge):
        mid='--'+xy(pts[(lo+hi)//2]) if order==2 else ''
        out.append(r'\draw[mesh] %s%s--%s;'%(xy(pts[lo]),mid,xy(pts[hi])))
    out+=labels
    for h,(x,y) in pts.items():
        out.append(r'\draw[BodyBlue,fill=white]%s circle (.043);'%xy((x,y)))
        key=(h-1)%n
        row=(h-1)//n
        if row==n-1:
            ylab=4.45-key*(.28 if n==9 else .50)
            out.append(r'\draw[Guide,thin]%s--(10.04,%.3f)node[right]{%d};'%(xy((x,y)),ylab,h));continue
        elif not row:pos='below'
        elif not key:pos='left'
        elif key==n-1:
            if row==1:pos='right'
            else:
                ylab=(.32+.24*(row-2)) if n==9 else (.8+.57*(row-2))
                out.append(r'\draw[Guide,thin]%s--(%.3f,%.3f)node[right]{%d};'%(xy((x,y)),x+.46,ylab,h));continue
        elif order==2 and h not in (21,23,25,39,41,43,57,59,61):continue
        else:pos='above left' if key!=n-2 else 'below left'
        out.append(r'\node[%s,fill=white,inner sep=.4pt,outer sep=1.5pt] at %s{%d};'%(pos,xy((x,y)),h))
    if order==1:
        out.append(r'\draw[measure](-.65,0)--node[fill=white]{2}(-.65,4.44);')
        out.append(r'\draw[measure](0.26,5.05)--node[fill=white]{4}(9.52,5.05);')
    local=[(.16,.18),(2.65,.16),(2.72,1.58),(.19,1.98)]
    if order==2:
        local.extend([(1.46,.17),(2.64,.84),(1.74,1.72),(.2,1.05),(1.18,.82)])
    if tri:
        local=[(.6,.14),(2.48,.14),(2.6,1.27),(.18,1.89)]
        if order==2:local+=[(1.64,.17),(2.65,.91),(1.12,1.03),(.2,.36),(2.46,1.6),(1.28,1.73),(.18,1.14),(1.48,.61)]
    for pt,k in zip(local,([1,2,3,3,4,5,4,1,2,5,6,6] if tri else range(1,10))):
        out.append(r'\node[text=ForceRed,font=\tiny,fill=white,inner sep=.2pt] at %s{%d};'%(xy(pt),k))
    out += [r'\node[font=\small] at (-1.13,2.22){(%s)};'%letter,r'\end{scope}']
    return out
if __name__=='__main__':
    code=[r'\resizebox{!}{21.3cm}{%',r'\begin{tikzpicture}[font=\scriptsize,inner sep=1.3pt,num/.style={draw=FieldTeal,fill=white,circle,font=\tiny,text=FieldTeal,inner sep=.5pt}]']
    for i,k in enumerate('abcd'):code+=make(1+i//2,i%2==0,-6.25*i,k)
    code+=[r'\end{tikzpicture}%',r'}']
    Path('figures/fig-13.4.2.tex').write_text('\n'.join(code)+'\n')
