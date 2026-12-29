"""Example 8.3.1. Assemble the octant and quadrant meshes, check Table 8.3.1
and regenerate the two TikZ plots. Run with Python 3 and NumPy."""
import numpy as np
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'figures'

def solve(n,tri):
    # Counterclockwise node order with vertex 2 at the right angle.
    if tri:
        pts=[(x,y) for x in range(n+1) for y in range(x+1)]
        cells=[]
        for y in range(n):
            for x in range(y,n):
                if x>y:
                    cells.append([(x+1,y+1),(x,y+1),(x,y)])
                cells.append([(x,y),(x+1,y),(x+1,y+1)])
        ke=np.array([[1,-1,0],[-1,2,-1],[0,-1,1]])/2
        fe=1/(6*n**2)
    else:
        pts=[(x,y) for y in range(n+1) for x in range(n+1)]
        cells=[[(x,y),(x+1,y),(x+1,y+1),(x,y+1)] for y in range(n) for x in range(n)]
        ke=np.array([[4,-1,-2,-1],[-1,4,-1,-2],[-2,-1,4,-1],[-1,-2,-1,4]])/6
        fe=1/(4*n**2)
    K=np.zeros((len(pts),len(pts)))
    F=np.zeros(len(pts))
    for cell in cells:
        ids=[pts.index(p) for p in cell]
        K[np.ix_(ids,ids)]+=ke
        F[ids]+=fe
    free=[i for i,p in enumerate(pts) if max(p)<n]
    U=np.zeros(len(pts))
    U[free]=np.linalg.solve(K[np.ix_(free,free)],F[free])
    Q=K@U-F
    assert np.allclose(Q[free],0) and np.isclose(Q.sum(),-F.sum())
    if n==2:
        print('T1' if tri else 'R1','Kff\n',K[np.ix_(free,free)],'U',U,'Q',Q)
    return np.array([U[pts.index((i,0))] for i in range(n+1)])

def series(x,flux=False):
    j=np.arange(1,51)
    a=(j-.5)*np.pi
    return (2*np.sum((-1.)**(j+1)*np.sinh(a*x)/np.cosh(a)/a**2) if flux
            else .5+2*np.sum((-1.)**j*np.cosh(a*x)/np.cosh(a)/a**3))
def ritz(x):return 5*(1-x*x)/16
T1,T2,R1,R2=(solve(n,t) for t in (True,False) for n in (2,4))
for x in np.linspace(0,1,5):
    vals=[np.interp(x,np.linspace(0,1,len(u)),u) for u in (T1,T2,R1,R2)]
    print(f'{x:.2f}',*(f'{v:.6f}' for v in vals+[ritz(x),series(x)]))

def render(flux):
    num=5 if flux else 4
    top=.7 if flux else .35
    buf=[r'% Regenerate with python tools/poisson.py',
         r'\begin{tikzpicture}[font=\footnotesize]',
         r'\draw[Ink] (0,0) rectangle (9,9);',
         r'\foreach \j in {0,...,50} \draw[Guide,thin] (.18*\j,0)--++(0,-.11) (.18*\j,9)--++(0,.11);',
         r'\foreach \j in {0,...,35} \draw[Guide,thin] (0,{9*\j/35})--++(-.11,0) (9,{9*\j/35})--++(.11,0);',
         r'\node at (4.5,-1.12){Coordinate, $x$};',
         r'\node[rotate=90] at (-1.74,4.5){Solution, $'+('q_x' if flux else 'u')+r'(x,0)$};']
    for i in range(6):
        buf.append(r'\draw (%g,0)--++(0,-.24) node[below]{$%.1f$};'%(1.8*i,.2*i))
    for j in range(8):
        buf.append(r'\draw (0,%.5f)--++(-.24,0) node[left]{$%.2f$};'%(9*j/7,top*j/7))
    def curve(xy,style):
        buf.append(r'\draw[thick,'+style+'] plot coordinates {\n'+' '.join('(%.5f,%.6f)'%(9*x,9*y/top) for x,y in xy)+'};')
    curve(((x,series(x,flux)) for x in np.linspace(0,1,101)),'Ink')
    if not flux:curve(((x,ritz(x)) for x in np.linspace(0,1,11)),'ForceRed,mark=*,mark size=1.65pt,densely dotted')
    for u,color,mark,ls in [(T1,'BodyBlue','diamond*','dashed'),(T2,'FieldTeal','*' if flux else 'triangle*','dash dot')]:
        x=np.linspace(0,1,len(u))
        xy=[(t,q) for i,q in enumerate(-np.diff(u)*(len(u)-1)) for t in x[i:i+2]] if flux else zip(x,u)
        curve(xy,color+',mark='+mark+',mark size=2pt,'+ls+',mark options={solid}')
    buf.append(r'\begin{scope}[shift={'+('(4.55,.28)' if flux else '(.41,2.1)')+'}]')
    legends=[('Ink','','Analytical','solid'),('FieldTeal','*' if flux else 'triangle*','FEM (mesh T2)','dash dot'),('BodyBlue','diamond*','FEM (mesh T1)','dashed')]
    if not flux:legends.append(('ForceRed','*','Ritz solution','densely dotted'))
    for i,(col,mark,title,ls) in enumerate(legends):
        buf.append(r'\draw[thick,%s,%s] (0,%.2f)--++(.69,0) node[right,Ink]{%s};'%(col,ls,.53*i,title))
        if mark:buf.append(r'\draw[%s] plot[only marks,mark=%s] coordinates {(.345,%.2f)};'%(col,mark,.53*i))
    buf.extend([r'\end{scope}',r'\begin{scope}[shift={'+('(1.61,6.68)' if flux else '(6.37,6.81)')+r'},font=\scriptsize]',
      r'\draw[profile,fill=Light] (0,0) rectangle (1.12,1.12);',
      r'\draw[axis] (0,0)--(1.55,0) node[right]{$x$};\draw[axis] (0,0)--(0,1.53) node[left]{$y$};',
      r'\node[left] at (0,.49){$\frac{\partial u}{\partial x}=0$};',
      r'\node[below] at (.56,0){$\frac{\partial u}{\partial y}=0$};',
      r'\node[above] at (.63,1.12){$u=0$};\node[right] at (1.12,.53){$u=0$};',
      r'\node[ellipse,draw=Guide,inner sep=1pt] (eq) at '+('(2.81,1.66)' if flux else '(-1.87,1.52)')+r'{$-\nabla^2u=1$};',
      r'\draw[Guide] (eq)--(.56,.66);',r'\end{scope}',r'\end{tikzpicture}'])
    (out/f'fig-8.3.{num}.tex').write_text('\n'.join(buf)+'\n')
render(False)
render(True)
