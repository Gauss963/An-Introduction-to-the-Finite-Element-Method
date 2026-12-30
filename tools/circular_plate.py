"""Reproduce the five Q9 elements, transient deflection and stress in Example 13.4.8."""
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.interpolate import CubicSpline
from stokes import basis

raw=Path('chapter13.tex').read_text().split('Transient analysis of a circular plate (SDT)')[1].splitlines()
connect=np.array([list(map(int,t.split()[:9])) for t in raw[4:9]])-1
points=np.array([float(z) for t in raw[9:19] for z in t.split() if z!='GLXY(I,J)']).reshape(-1,2)
constraints=np.array([int(z) for t in raw[20:23] for z in t.split()]).reshape(-1,2)
assert points.shape==(29,2) and constraints.shape==(27,2)
def model():
    h=20
    nu=.3;G=38.45
    C=np.array([[100,30,0],[30,100,0],[0,0,G*(1-nu**2)]])/(1-nu**2)
    K=np.zeros((87,87));M=K.copy();F=np.zeros(87);R=F.copy()
    for idx,t in enumerate(connect):
        a=(3*t[:,None]+np.arange(3)).ravel()
        ii=np.ix_(a,a)
        for shear in [True,False]:
            pts,wt=np.polynomial.legendre.leggauss(2 if shear else 3)
            for x,w in zip(pts,wt):
                for y,v in zip(pts,wt):
                    p,dp=basis(x,2);q,dq=basis(y,2)
                    perm=[0,2,8,6,1,5,7,3,4]
                    N=np.kron(q,p)[perm]
                    D=np.array([np.kron(q,dp),np.kron(dq,p)])[:,perm]
                    J=D@points[t]
                    dv=np.linalg.det(J)*v*w
                    assert dv>0
                    dx,dy=np.linalg.solve(J,D)
                    B=np.zeros((3,27))
                    B[0,1::3]=dx;B[1,2::3]=dy
                    B[2,1::3]=dy;B[2,2::3]=dx
                    if shear:
                        S=np.zeros((2,27))
                        S[0,::3]=dx;S[1,::3]=dy
                        S[0,1::3]=S[1,2::3]=N
                        K[ii]+=dv*(5/6)*G*h*S.T@S
                        if idx==0 and x<0 and y<0:R[a]=h/2*C[0]@B
                    else:
                        K[ii]+=dv*h**3/12*B.T@C@B
                        M[ii]+=dv*10*np.kron(np.outer(N,N),np.diag([h,h**3/12,h**3/12]))
                        F[a[::3]]+=dv*N
    free=np.delete(np.arange(87),3*(constraints[:,0]-1)+constraints[:,1]-1)
    ii=np.ix_(free,free)
    lam,U=eigh(K[ii],M[ii])
    dt=2.5
    phase=2*np.arctan(np.sqrt(lam)*dt/2)
    y=U@((U.T@F[free]/lam)[:,None]*(1-np.cos(np.outer(phase,np.arange(0,201,10)))))
    return np.column_stack([np.arange(0,501,25),y[0],R[free]@y])
if __name__=='__main__':print(model().round(3))
def plots():
    a=[r'''\begin{tikzpicture}[x=.036cm,y=.036cm,font=\small,inner sep=1.6pt]
\draw[Guide,dashed] (90:100) arc(90:360:100);
\draw[axis] (0,-105)--(0,118)node[above]{$y$};
\draw[axis] (-105,0)--(121,0)node[right]{$x$};
\fill[Light](0,0)--(100,0)arc(0:90:100)--cycle;
\path[support](100,0)arc(0:90:100)--(0,107)arc(90:0:107)--cycle;
\draw[profile](100,0)arc(0:90:100)--(0,0)--cycle;
\draw[Guide,-Stealth] (0,0)--node[fill=white,sloped]{$R=100$ in.}(207:100);
\draw[Guide] (0,65)--(-24,51)node[left,Ink]{$\phi_x=0$}
 (42,0)--(30,-28)node[below,Ink]{$\phi_y=0$}
 (55:102)--(99,101)node[right,Ink]{$w=\phi_x=\phi_y=0$};
\node[align=left,anchor=west] at (112,-55){$E=100$ psi, $\nu=0.3$,\\[3pt]$\rho=10\ \mathrm{slugs/in.^3}$,\\[3pt]$R=100$ in., $h=20$ in.,\\[3pt]$q_0=1$ psi, $\Delta t=2.5$ s,\\[3pt]$\alpha=0.5,\ \gamma=0.5$};''']
    for j,(x,y) in enumerate(points,1):a.append(r'\coordinate (p%d) at (%.5f,%.5f);'%(j,x,y))
    for path in [[5,6,7,8,9],[15,16,17,18,19],[7,12,17,22,27]]:
        a.append(r'\draw[mesh] '+'--'.join('(p%d)'%i for i in path)+';')
    for j in range(1,30):
        a.append(r'\node[dot] at (p%d){};'%j)
        pos={1:'below left=1.4pt',3:'below left=1pt',7:'left=1.8pt,yshift=-1pt',11:'below left=1pt',17:'left=2pt,yshift=1pt',21:'below=1.5pt',22:'right=1.5pt',23:'left=1.5pt',26:'above right=5pt',27:'above right=5pt',28:'above right=5pt',29:'above left'}
        if j in [2,5,10,15,20,25]:pos[j]='below=2pt' if j!=25 else 'below right=3pt'
        if j in [4,9,14,19,24]:pos[j]='left=2pt'
        if j in pos:a.append(r'\node[%s,font=\scriptsize] at (p%d){%d};'%(pos[j],j,j))
    a.append(r'\end{tikzpicture}')
    Path('figures/fig-13.5.7.tex').write_text('\n'.join(a)+'\n')
    s=[r'''\begin{tikzpicture}[x=.024cm,y=.115cm,font=\small]
\draw[profile] (0,-20) rectangle (500,60);
\draw[guide] (0,0)--(500,0);
\foreach \i in {0,10,...,500}\draw[Guide] (\i,60)--++(0,1) (\i,-20)--++(0,-1);
\foreach \i in {0,50,...,500}\draw (\i,-20)--++(0,-1.6)node[below]{\i};
\foreach \j in {-20,0,20,40,60}\draw(0,\j)--++(-7,0)node[left]{$\j$};
\node at (250,-29){Time, $t$};
\node[rotate=90] at (-65,20){Center deflection and stress};
\node[anchor=north west,align=left] at (259,59){$E=100$ psi, $\nu=0.3$\\[3pt]$\rho=10\ \mathrm{slugs/in.^3}$\\[3pt]$R=100$ in., $h=20$ in.\\[3pt]$q_0=1$ psi, $\Delta t=2.5$ s\\[3pt]$\alpha=0.5,\ \gamma=0.5$};
\draw[profile] (91,-5)--(129,-5)node[right]{$w(0,0)$};
\draw[ForceRed,thick,dashed] (91,-10)--(129,-10)node[right]{$\sigma_{xx}(A,A)$};
\node at (250,-16){$A={}$the first Gauss point of element 1};''']
    t,w,sig=model().T
    x=np.linspace(0,500,251)
    for val,style in ((w,'profile'),(sig,'ForceRed,thick,dashed')):
        pts=' '.join('(%.0f,%.5f)'%(u,v) for u,v in zip(x,CubicSpline(t,val,bc_type="natural")(x)))
        s.append(r'\draw[%s] plot coordinates{%s};'%(style,pts))
    s.append(r'\end{tikzpicture}')
    Path('figures/fig-13.5.8.tex').write_text('\n'.join(s)+'\n')
if __name__=='__main__':plots()
