"""Tables 8.5.3 and 8.5.4, Fig. 8.5.15. Unit square, upper right quarter."""
from pathlib import Path
import numpy as np
from itertools import product
import contourpy
out=Path(__file__).resolve().parents[1]
def solve(n,p):
    m=n*p+1
    A=np.zeros((m*m,m*m))
    b=np.zeros(m*m)
    M=np.array([[2,1],[1,2]])/6 if p==1 else np.array([[4,2,-1],[2,16,2],[-1,2,4]])/30
    S=np.array([[1,-1],[-1,1]]) if p==1 else np.array([[7,-8,1],[-8,16,-8],[1,-8,7]])/3
    T=np.kron(S,M)+np.kron(M,S)
    F=np.kron(M,M).sum(axis=0)*.5/n**2
    for i,j in product(range(n), repeat=2):
        t=[(i*p+k)*m+j*p+l for k,l in product(range(p+1),repeat=2)]
        A[np.ix_(t,t)]+=T
        b[t]+=F
    free=[i*m+j for i,j in product(range(m-1),repeat=2)]
    u=np.zeros(m*m)
    u[free]=np.linalg.solve(A[np.ix_(free,free)],b[free])
    return u.reshape(m,m)
def stresses(u):
    n=len(u)-1
    xz=n*(u[1:,1:]+u[:-1,1:]-u[1:,:-1]-u[:-1,:-1])
    yz=-n*(u[1:,1:]+u[1:,:-1]-u[:-1,1:]-u[:-1,:-1])
    return xz,yz
def analytical(x,y):
    n=np.arange(120)
    k=(2*n+1)*np.pi
    return 2*x-8*np.sum((-1.)**n*np.sin(k*x)*np.cosh(k*y)/np.cosh(k/2)/k**2)
def check():
    for k in (3,4):
        rows=(out/'chapter8.tex').read_text().split(r'\tabcap{8.5.'+str(k)+'}')[1].split(r'\midrule')[1].split(r'\bottomrule')[0]
        u=[solve(n,1) for n in (2,4,8)]
        if k==3:u.extend(solve(n,2) for n in (1,2,4))
        for row in rows.strip().splitlines():
            x,y,*data=row.strip(' \\').split(' & ')
            x,y=float(x),float(y)
            vals=[]
            for field in u:
                i,j=2*(len(field)-1)*np.array([x,y])-(.5 if k==4 else 0)
                if not i.is_integer() or not j.is_integer():vals.append(None)
                else: vals.append((field if k==3 else stresses(field)[1])[int(i),int(j)])
            if k==4:vals.append(analytical(x,y))
            for col,(val,ref) in enumerate(zip(vals,data,strict=True)):
                if ref!=('---' if val is None else f'{val:.{len(ref)-2}f}'):
                    print('Table',k,x,y,col+1,ref,val)
def pt(p):return '(%.5f,%.5f)'%tuple(p)
def render():
    u=solve(8,1)
    xz,yz=stresses(u)
    plots=[]
    s=plots.append
    s(r'\begin{tikzpicture}[font=\small]')
    for k,name in enumerate('ab'):
        s(fr'\begin{{scope}}[yshift={-10.55*k}cm,x=18cm,y=18cm]')
        if k==0:
            grid=np.linspace(0,.5,9)
            cg=contourpy.contour_generator(x=grid,y=grid,z=u.T)
            for i in range(1,15):
                level=i/100
                pts=cg.lines(level)[0]
                s(fr'\draw[BodyBlue!{6*i+12}!FieldTeal] '+'--'.join(map(pt,pts))+';')
                if i%2==0 and i<=12:
                    a,b=min(zip(pts,pts[1:]),key=lambda ab:np.linalg.norm(np.mean(ab,axis=0)-(.4-.018*i,.45-.024*i)))
                    s(r'\path '+pt(a)+'--'+pt(b)+r' node[pos=.5,sloped,fill=white,inner sep=.55pt,font=\scriptsize]'+f'{{{level:.2f}}};')
        else:
            for i in range(1,8):
                s(fr'\draw[Guide!55,thin] ({i/16},0)--({i/16},.5) (0,{i/16})--(.5,{i/16});')
            for i,j in product(range(8),repeat=2):
                p=(np.array([i,j])+.5)/16
                d=np.array([xz[i,j],yz[i,j]])*.042
                s(r'\draw[FieldTeal,semithick,-{Stealth[length=1.15mm]}] '+pt(p-d)+'--'+pt(p+d)+';')
        s(r'''\draw[profile] (0,0) rectangle (.5,.5);
\foreach \a in {0,0.1,0.2,0.3,0.4,0.5}{
 \draw (\a,.009)--(\a,0) node[below]{\a};
 \draw (.009,\a)--(0,\a) node[left]{\a};}
\node at (.25,-.052){('''+name+r')};\end{scope}')
    s(r'\end{tikzpicture}')
    (out/'figures/fig-8.5.15.tex').write_text('\n'.join(plots)+'\n')
if __name__=='__main__':
    render()
    check()
