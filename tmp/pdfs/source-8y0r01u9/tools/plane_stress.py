"""Plane stress examples 11.7.1--3. Static displacement, frequencies and Newmark histories."""
import numpy as np
from scipy.linalg import eigvalsh,solve
from stokes import basis
from pathlib import Path
def shape(k,tri):
    t,w=np.polynomial.legendre.leggauss(k+1)
    for x,a in zip(t,w):
        for y,b in zip(t,w):
            if tri:
                r=(1+x)/2;s=(1+y)*(1-r)/2
                L=np.array([1-r-s,r,s])
                D=np.array([[-1,1,0],[-1,0,1]])
                if k==1:N=L
                else:
                    z=[1,2,0]
                    N=np.r_[L*(2*L-1),4*L*L[z]]
                    D=np.c_[D*(4*L-1),4*(D*L[z]+D[:,z]*L)]
                yield N,D,a*b*(1-r)/4
            else:
                p,dp=basis(x,k);q,dq=basis(y,k)
                yield np.kron(q,p),np.array([np.kron(q,dp),np.kron(dq,p)]),a*b
def elem(coords,k,tri,C):
    n=2*len(coords)
    K=np.zeros((n,n)); M=K.copy()
    for N,D,w in shape(k,tri):
        J=D@coords
        W=np.linalg.det(J)*w
        dx,dy=np.linalg.solve(J,D)
        B=np.zeros((3,n))
        B[0,::2]=dx; B[1,1::2]=dy;B[2,::2]=dy;B[2,1::2]=dx
        K+=W*B.T@C@B
        M+=np.kron(W*np.outer(N,N),np.eye(2))
    return K,M
def model(nx,ny,k=1,tri=False,plate=False,ortho=False):
    E,X,Y,G,v=30e6,30e6,30e6,12e6,.25
    if ortho:X,Y,G,v=31e6,2.7e6,.75e6,.28
    C=np.array([[X,v*Y,0],[v*Y,Y,0],[0,0,0]])/(1-v*v*Y/X)
    C[2,2]=G
    L,H,h=(120,160,.036) if plate else (10,2,1)
    n=nx*k+1;m=ny*k+1
    y,x=np.mgrid[0:m,0:n]
    coords=np.c_[x.ravel()*L/(n-1),y.ravel()*H/(m-1)]
    dof=np.arange(2*n*m).reshape(m,n,2)
    K=np.zeros((2*n*m,2*n*m));M=K.copy()
    F=np.zeros(2*n*m)
    cells=[np.arange((k+1)**2)]
    if tri:cells=[[0,1,3],[3,2,0]] if k==1 else [[0,2,8,1,5,4],[8,6,0,7,3,4]]
    for cell in cells:
        nodes=dof[:k+1,:k+1].reshape(-1,2)[cell,0]//2
        ke,me=elem(coords[nodes],k,tri,C)
        for j in range(ny):
            for i in range(nx):
                e=dof[j*k:j*k+k+1,i*k:i*k+k+1].reshape(-1,2)[cell].ravel()
                K[np.ix_(e,e)]+=h*ke
                M[np.ix_(e,e)]+=h*.0088255*me
    if plate:
        fixed=dof[:,0,:].ravel()
    else:
        fixed=np.r_[dof[:,-1,0],dof[m//2,-1,1]]
    for j in range(ny):
        e=dof[j*k:j*k+k+1,-1,0] if plate else dof[j*k:j*k+k+1,0,1]
        F[e]+=(1600 if plate else -300)/ny*(np.array([.5,.5]) if k==1 else np.array([1,4,1])/6)
    f=np.setdiff1d(np.arange(len(F)),fixed)
    return K[np.ix_(f,f)],M[np.ix_(f,f)],F[f],f,dof
def history(x,k,gamma=.5,initial=False):
    K,M,F,f,d=model(x,2//k,k)
    dt=.00025
    a=solve(M,F) if initial else F*0
    u=F*0;v=u.copy(); hist=[]
    for _ in range(20):
        p=u+dt*v+dt**2*(1-gamma)/2*a
        b=solve(M+gamma/2*dt**2*K,F-K@p)
        u=p+gamma*dt**2/2*b
        v+=dt/2*(a+b)
        a=b
        hist.append(u[1])
    return np.array(hist)
if __name__=='__main__':
    for tri in (True,False):
        for ortho in (False,True):
            K,M,F,f,d=model(1,1,tri=tri,plate=True,ortho=ortho)
            print('plate',tri,ortho,(solve(K,F)*1e4).round(4))
        for k in (1,2):
            for n in (4,8,16):
                K,M,F,f,d=model(n//k,2//k,k,tri)
                w=np.sqrt(eigvalsh(K,M))
                print(tri,k,n//k, -100*solve(K,F)[np.where(f==d[1,0,1])[0][0]],w[:10].round(1),np.sqrt(12)/w[-1])
    for initial in (True,False):
        for g in (.5,1/3):
            print(initial,g,(history(4,1,g,initial)*1000).round(4))

def graph(stability):
    low,high=(-10,4) if stability else (-12,0)
    tex=[r'\begin{tikzpicture}[font=\footnotesize]']
    add=tex.append
    def pt(i,v):return '(%.5f,%.5f)'%(i*.485,(v-low)*8/(high-low))
    add(r'\draw (0,0) rectangle (9.7,8);')
    for i in range(26):
        l=.21 if i%5==0 else .09
        add(r'\draw[Guide] (%.4f,0)--+(0,-%g) (%.4f,8)--+(0,%g);'%(i*.388,l,i*.388,l))
        if i%5==0:add(r'\node[below] at (%.3f,-.18){$%.3f$};'%(i*.388,i*.0002))
    for i in range(low*5,high*5+1):
        major=i%(10 if stability else 5)==0
        l=.21 if major else .09
        y=(i/5-low)*8/(high-low)
        add(r'\draw[Guide] (0,%g)--+(-%g,0) (9.7,%g)--+(%g,0);'%(y,l,y,l))
        if major:add(r'\node[left] at (-.2,%g){$%d$};'%(y,i//5))
    add(r'''\node at (4.85,-.99){Time, $t$};
\node[rotate=90] at (-1.49,4){Deflection, $u_y(0,0)$ $(\times10^{-3})$};''')
    cases=[(4,1,.5,'BodyBlue,mark=*',r'$\alpha=0.5,\;\gamma=0.5$'),(4,1,1/3,'ForceRed,dashed',r'$\alpha=0.5,\;\gamma=\frac13$')] if stability else [
        (2,2,.5,'BodyBlue,mark=*',r'$2\times1$ Q9'),(4,1,.5,'ForceRed,dashed,mark=diamond*',r'$4\times2$ L4'),
        (4,2,.5,'FieldTeal,mark=+',r'$4\times1$ Q9'),(8,1,.5,'Ink,dashed,mark=triangle',r'$8\times2$ L4')]
    for j,(x,k,g,style,label) in enumerate(cases):
        vals=history(x,k,g)*1000
        if g<.5:vals=vals[:9]
        style+=',semithick,mark size=1.5pt,mark options={solid}'
        add(r'\draw[%s] plot coordinates {%s};'%(style,' '.join(pt(i,v) for i,v in enumerate(vals,1))))
        y=1.82-.69*j if stability else 7.44-.59*j
        add(r'\begin{scope}[shift={(%g,%g)}]'%(4.68 if stability else 3.07,y))
        add(r'\draw[%s,mark indices={2}] plot coordinates {(0,0)(.4,0)(.8,0)};'%style)
        add(r'\node[right] at (.94,0){%s};\end{scope}'%label)
    if stability:
        add(r'''\draw[Guide] (4.31,6.52)--(3.94,6.2) node[left,ForceRed]{Unstable};
\node at (7.35,.41){$\Delta t=0.25\times 10^{-3}$};''')
    else:add(r'\node at (6.16,.41){$\alpha=0.5,\;\gamma=0.5,\;\Delta t=0.25\times10^{-3}$};')
    add(r'\begin{scope}[shift={(%g,%g)}]'%((6.19,6.92) if stability else (.56,1.77)))
    add(r'''\draw[profile,fill=Light] (0,0) rectangle (2.8,.23);
\path[support] (2.8,-.23) rectangle (3.14,.48);
\draw[Ink,thick] (2.8,-.23)--(2.8,.48);
\draw[load,thick] (0,.91)--(0,.21);
\node[dot] at (0,0){};
\end{scope}
\end{tikzpicture}''')
    (Path(__file__).resolve().parents[1]/'figures'/('fig-11.7.%d.tex'%(3 if stability else 4))).write_text('\n'.join(tex)+'\n')
if __name__=='__main__':
    graph(True)
    graph(False)
