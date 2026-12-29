"""Table 9.3.1 and Example 9.3.3. Run in the project directory."""
from pathlib import Path
from itertools import product
import numpy as np
from numpy.polynomial.legendre import leggauss
for n in range(1,5):
    u=leggauss(n)[0]
    m=','.join(f'{x:.7f}' for x in u)
    f=[r'\begin{tikzpicture}[font=\scriptsize,inner sep=1pt,baseline=-2pt]',
       r'\path[use as bounding box] (-3.15,-1.37) rectangle (2.35,2.08);',
       r'\draw[profile,fill=Light] (-1,-1) rectangle (1,1);',
       r'\draw[axis] (0,0)--(1.69,0) node[right]{$\xi$};',
       r'\draw[axis] (0,0)--(0,1.77) node[above]{$\eta$};']
    if n>1:
        for x in u:
            if abs(x)<.01:label='0'
            else:label=('-' if x<0 else '')+([None,None,r'\sqrt{\tfrac13}',r'\sqrt{\tfrac35}',r'0.861\ldots' if abs(x)>.5 else r'0.339\ldots'][n])
            f.append(r'\draw[guide] (-1.4,%f) node[left]{$\eta=%s$}--(1.19,%f) (%f,-1.2)--(%f,1.23);'%(x,label,x,x,x))
            if abs(x)<.01:f.append(r'\node[fill=white] at (0,1.19){$\xi=0$};')
            elif n!=4 or abs(x)>.5:
                f.append(r'\node[%s] at (%f,1.49){$\xi=%s$};'%('left' if x<0 else 'right',x*.72,label))
    f+=[r'\foreach \x in {'+m+r'}\foreach \y in {'+m+r'}\node[dot,fill=ForceRed,inner sep=1.8pt] at (\x,\y){};',r'\end{tikzpicture}']
    Path('figures/fig-9.3.1-gauss%d.tex'%n).write_text('\n'.join(f)+'\n')
def integrate(n):
    nodes=np.array([[0,0],[5,-1],[4,5],[1,4]])
    a,b=np.array([[-1,-1],[1,-1],[1,1],[-1,1]]).T
    S=np.zeros((4,4,4))
    for (x,w),(y,v) in product(zip(*leggauss(n)),repeat=2):
        p=(1+a*x)*(1+b*y)/4
        D=np.array([a*(1+b*y),b*(1+a*x)])/4
        J=D@nodes
        det=np.linalg.det(J)
        assert abs(det-(20+4*x-5*y)/4)<1e-12
        dx,dy=np.linalg.solve(J,D)
        S+=det*w*v*np.array([np.outer(i,j) for i,j in ((p,p),(dx,dx),(dy,dy),(dx,dy))])
    return S
print(np.round(integrate(2),5))
print('3x3',integrate(3)[1,0,1])

# Table 9.3.2. Preserve the original labels in the last panel.
import math
centroid=(1/3,)*3
def orbit(t):
    return [tuple(t if i==j else (1-t)/2 for i in range(3)) for j in range(3)]
outer=orbit(.797426985353)
inner=orbit(.059715871789)
for n,pairs,pos in [
 (1,[(centroid,1)],['above right']),
 (3,[(q,1/3) for q in [(0.5,0,.5),(.5,.5,0),(0,.5,.5)]],['right','left','above']),
 (4,[(centroid,-27/48)]+[(q,25/48) for q in orbit(.6)],['above right','left','above','above']),
 (7,[(centroid,.225)]+[(q,.125939180544) for q in outer]+[(q,.132394152788) for q in inner],['above right','left','right','below','above','left','above right'])]:
    order={1:1,3:2,4:3,7:5}[n]
    for i in range(order+1):
        for j in range(order+1-i):
            integral=sum(w*x**i*y**j for (x,y,_),w in pairs)/2
            assert abs(integral-math.factorial(i)*math.factorial(j)/math.factorial(i+j+2))<1e-11
    f=[r'\begin{tikzpicture}[font=\scriptsize,inner sep=.6pt,baseline=1.05cm]',
       r'\draw[profile,fill=Light] (1.46,2.81)--(0,.99)--(2.9,0)--cycle;']
    if n!=3:f.append(r'\draw[Guide,thin] (1.46,2.81)--(1.45,.495) (0,.99)--(2.18,1.405) (2.9,0)--(.73,1.9);')
    orderpts={3:[1,0,2],7:[0,6,4,5,3,1,2]}.get(n,range(n))
    for letter,k,anchor in zip('abcdefg',orderpts,pos):
        (a,b,c),w=pairs[k]
        f.append(r'\node[dot,fill=ForceRed,label=%s:$%s$] at (%.6f,%.6f){};'%(anchor,letter,1.46*a+2.9*c,2.81*a+.99*b))
    Path('figures/fig-9.3.2-tri%d.tex'%n).write_text('\n'.join(f+[r'\end{tikzpicture}'])+'\n')
