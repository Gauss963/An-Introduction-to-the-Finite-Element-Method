"""Transient heat conduction, Example 6.2.1, Figs. 6.2.3 and 6.2.4."""
import numpy as np
from pathlib import Path

def solve(mesh,alpha,dt=.05,steps=20):
    n=int(mesh[:-1])
    if mesh[-1]=='L':
        K=n*np.array([[1,-1],[-1,1]])
        M=np.array([[2,1],[1,2]])/(6*n)
    else:
        K=n*np.array([[7,-8,1],[-8,16,-8],[1,-8,7]])/3
        M=np.array([[4,2,-1],[2,16,2],[-1,2,4]])/(30*n)
    d=len(M)-1
    A=np.zeros((d*n+1,d*n+1))
    B=np.zeros_like(A)
    for i in range(n):
        j=slice(i*d,(i+1)*d+1)
        A[j,j]+=M+alpha*dt*K
        B[j,j]+=M-(1-alpha)*dt*K
    S=np.linalg.solve(A[1:,1:],B[1:,1:])
    u=np.ones(n*d)
    y=[1.]
    for _ in range(steps):
        u=S@u
        y.append(u[-1])
    return np.array(y)

def table():
    t=np.arange(21)/20
    k=(np.arange(50)+.5)*np.pi
    exact=np.exp(-np.outer(t,k*k))@(2*np.sin(k)/k)
    exact[0]=1
    return np.column_stack([t,solve('1L',0),solve('1L',1),*[solve(m,.5) for m in ['1L','2L','4L','8L','1Q','2Q','4Q']],exact])

def render(k,params,xmax,ymin,ymax,dx,dy,xlab,ylab):
    W,H=10.2,7.6
    sx,sy=W/xmax,H/(ymax-ymin)
    s=[r'\begin{tikzpicture}[font=\footnotesize]']
    for x in np.arange(0,xmax+.00001,dx):
        s.append(r'\draw[Guide!28] (%f,0)--(%f,%g);\draw[Guide] (%f,0)--++(0,-.10) node[below]{$%s$};'%(x*sx,x*sx,H,x*sx,xlab%x))
    for y in np.arange(ymin,ymax+.00001,dy):
        yy=(y-ymin)*sy
        s.append(r'\draw[%s] (0,%f)--(%g,%f);\draw[Guide] (0,%f)--++(-.10,0) node[left]{$%s$};'%('Guide!28' if abs(y)>1e-9 else 'Guide',yy,W,yy,yy,ylab%(0 if abs(y)<1e-9 else y)))
    s.extend([r'\draw[Ink] (0,0) rectangle (10.2,7.6);',r'\node[rotate=90] at (-1.63,3.8){%s};'% (r'Temperature, $u(1,t)$' if k<5 else r'Center deflection, $w(0.5,t)$'),r'\node at (5.1,-.95){Time, $t$};'])
    for i,(x,y,col,mark,sty,label,step) in enumerate(params):
        coords=' '.join('(%.6f,%.6f)'%(a*sx,(b-ymin)*sy) for a,b in zip(x,y))
        s.append(r'\draw[%s,%s] plot coordinates {%s};'%(col,sty,coords))
        if mark:
            s.append(r'\draw[%s] plot[only marks,mark=%s,mark size=1.55pt,mark repeat=%d] coordinates {%s};'%(col,mark,step,coords))
        lx,ly=(3.29,6.31-i*.54) if k==4 else (.15,-1.56-.53*i)
        if k==5:lx,ly=5.02,3.02-i*.58
        if k==7:lx,ly=.42,2.28-i*.55
        s.append(r'\draw[%s,%s] (%g,%g)--++(.82,0) node[right]{%s};'%(col,sty,lx,ly,label))
        if mark:s.append(r'\draw[%s] plot[only marks,mark=%s,mark size=1.55pt] coordinates {(%f,%f)};'%(col,mark,lx+.41,ly))
    if k==4:s.append(r'\node at (5.9,7.01){$\Delta t=0.05$};')
    if k==5:s.extend([r'\draw[truss] (6.95,6.62)--(8.76,6.62);',
        r'\foreach \x/\d in {6.95/-1,8.76/1}{\path[support] (\x,6.27) rectangle (\x+.29*\d,6.97);\draw[thick] (\x,6.27)--(\x,6.97);}',r'\node at (2.11,2.04){$\alpha=0.5$};'])
    if k==7:s.append(r'\node at (5.1,7.10){$\Delta t=0.005,\ \alpha=0.5,\ \gamma=0.5,\ H=0.01$};')
    s.append(r'\end{tikzpicture}')
    (Path(__file__).resolve().parents[1]/('figures/fig-6.2.%d.tex'%k)).write_text('\n'.join(s)+'\n')

if __name__=='__main__':
    # The 2L curves are sampled at every fifth increment as in Fig. 6.2.3.
    p=[]
    for mesh,a,dt,steps,stride,c,m,sty in [('1L',0,.675,9,1,'BodyBlue','diamond','thick'),('2L',0,.065,40,5,'ForceRed','*','thick,dashed'),('2L',.5,.065,80,5,'FieldTeal','o','thick')]:
        p.append((np.arange(steps+1)[::stride]*dt,solve(mesh,a,dt,steps)[::stride],c,m,sty,r'%s linear element%s ($\alpha=%.1f,\ \Delta t=%.3f$)'%(mesh[0],'' if mesh=='1L' else 's',a,dt),1))
    render(3,p,6.5,-2.5,2,1,.5,'%.1f','%.2f')
    p=[]
    for mesh,a,c,m,sty in [('1Q',.5,'BodyBlue','diamond*','thick'),('1Q',0,'ForceRed','triangle*','dashed'),('2L',.5,'FieldTeal','diamond','semithick'),('2L',0,'violet','triangle','dashed')]:
        p.append((np.arange(51)*.05,solve(mesh,a,.05,50),c,m,sty,('1 quadratic element' if mesh=='1Q' else '2 linear elements')+r' ($\alpha=%.1f$)'%a,2))
    render(4,p,2.5,0,1.5,.5,.5,'%.1f','%.2f')
    for line in table():print(' '.join('%.4f'%x for x in line))
