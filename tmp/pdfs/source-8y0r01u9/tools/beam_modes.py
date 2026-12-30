"""Cantilever beam, (6.1.49) with consistent mass per length integrated over each element."""
from pathlib import Path
from scipy.linalg import eigh
import numpy as np

def solve(n,s):
    h=1/n
    r=1/(12*s*s)
    a=3*r/h**2
    p,q=h*h*(1.5+6*a),h*h*(1.5-6*a)
    ke=np.array([[6,-3*h,-6,-3*h],[-3*h,p,3*h,q],[-6,3*h,6,3*h],[-3*h,q,3*h,p]])/(6*a*h**3)
    me=np.kron([[2,1],[1,2]],np.diag([1,r]))*h/6
    K=np.zeros((2*n+2,2*n+2))
    M=np.zeros_like(K)
    for j in range(n):
        u=slice(2*j,2*j+4)
        K[u,u]+=ke
        M[u,u]+=me
    d,V=eigh(K[2:,2:],M[2:,2:])
    assert np.allclose(V.T@M[2:,2:]@V,np.eye(2*n))
    W=np.vstack((np.zeros(4),V[::2,:4]))
    return np.sqrt(d[:4]),W*np.sign(W[-1])*[-1,1,-1,-1]

def render(U):
    s=[r'\begin{tikzpicture}[x=8.65cm,y=2.16cm,font=\footnotesize]']
    for y in np.arange(-2,2.01,.5):
        s.append(r'\draw[Guide!24] (0,%g)--(1,%g);\draw[Guide] (0,%g)--++(-.012,0) node[left]{$%.2f$};'%(y,y,y,y))
    for i in range(6):
        x=i/5
        s.append(r'\draw[Guide!24] (%g,-2)--(%g,2);\draw[Guide] (%g,-2)--++(0,-.045) node[below]{$%.1f$};'%(x,x,x,x))
    s+=[r'\draw[Ink] (0,-2) rectangle (1,2);',r'\node[rotate=90] at (-.166,0){Mode shapes, $W(x)$};',r'\node at (.5,-2.46){Coordinate, $x$};']
    for i,(col,mark,x,y) in enumerate([('BodyBlue','o',.665,-1.71),('FieldTeal','triangle*',.819,-.6),('ForceRed','diamond*',.463,1.14),('violet','*',.32,1.68)]):
        print(i+1,U[:,i].round(3))
        s.append(r'\draw[%s,thick] plot[mark=%s,mark size=1.7pt] coordinates {'%(col,mark)+' '.join('(%.6f,%.6f)'%(j/16,v) for j,v in enumerate(U[:,i]))+'};')
        s.append(r'\node[%s] at (%g,%g){Mode %d};'%(col,x,y,i+1))
    s.append(r'\end{tikzpicture}')
    (Path(__file__).resolve().parents[1]/'figures/fig-6.1.5.tex').write_text('\n'.join(s)+'\n')
if __name__=='__main__':
    for n in [4,8,16]:
        for s in [100,10]:
            w,U=solve(n,s)
            print(n,s,w.round(4))
    render(U)
