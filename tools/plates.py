"""Reddy, Chapter 12. Independent checks of SDT tables and plots.
Degrees of freedom at each node: transverse displacement and rotations x,y.
Run from the project root. NumPy, SciPy, and the local stokes.py are required.
"""
import numpy as np
from scipy.linalg import eigh,solve
from pathlib import Path
from stokes import basis
from functools import lru_cache

def material(nu,ortho):
    X,Y,G=(31.8,1.02,.96) if ortho else (1,1,.5/(1+nu))
    C=np.array([[X,nu*Y,0],[nu*Y,Y,0],[0,0,0]])/(1-nu**2*Y/X)
    C[2,2]=G
    return C,G

def matrices(k,w,b,x,y):
    p,dp=basis(x,k);q,dq=basis(y,k)
    N=np.kron(q,p)
    dx,dy=2*np.kron(q,dp)/w,2*np.kron(dq,p)/b
    B=np.zeros((3,3*len(N)))
    B[0,1::3]=dx; B[1,2::3]=dy
    B[2,1::3]=dy; B[2,2::3]=dx
    S=np.zeros_like(B[:2])
    S[0,::3]=dx;S[1,::3]=dy
    S[0,1::3]=N; S[1,2::3]=N
    return B,S,N

@lru_cache(None)
def element(k,w,b,h,nu,ortho,full,ks):
    C,G=material(nu,ortho)
    K=np.zeros((3*(k+1)**2,)*2)
    M=K.copy();F=np.zeros(len(K))
    for shear in (True,False):
        pts,wt=np.polynomial.legendre.leggauss(k+1-int(shear and not full))
        for x,a in zip(pts,wt):
            for y,t in zip(pts,wt):
                B,S,N=matrices(k,w,b,x,y)
                dv=w*b*a*t/4
                if shear:
                    K+=dv*ks*h*G*(S.T@S)
                else:
                    K+=dv*h**3/12*(B.T@C@B)
                    M+=dv*np.kron(np.outer(N,N),np.diag([h,h**3/12,h**3/12]))
                    F[::3]+=dv*N
    return K,M,F

def model(X,Y,k,h,nu,clamped=False,ortho=False,full=False,ks=5/6,patch=False):
    nx,ny=len(X)-1,len(Y)-1
    u=np.arange(3*(nx*k+1)*(ny*k+1)).reshape(ny*k+1,nx*k+1,3)
    K=np.zeros((u.size,u.size)); M=K.copy();F=np.zeros(u.size)
    for i,w in enumerate(np.diff(X)):
        for j,b in enumerate(np.diff(Y)):
            e=u[j*k:j*k+k+1,i*k:i*k+k+1].ravel()
            ke,me,fe=element(k,w,b,h,nu,ortho,full,ks)
            K[np.ix_(e,e)]+=ke
            M[np.ix_(e,e)]+=me
            if not patch or (i<2 and j<2):F[e]+=fe
    free=np.ones(u.shape,bool)
    free[0,:,2]=free[:,0,1]=False
    free[-1,:,[0,1]]=free[:,-1,[0,2]]=False
    if clamped:free[-1]=free[:,-1]=False
    ii=u[free]
    L=np.ix_(ii,ii)
    C,G=material(nu,ortho)
    x=-np.sqrt((k-1)/(k+1))
    B,_,_=matrices(k,X[1],Y[1],x,x)
    R=np.zeros((3,u.size))
    R[:,u[:k+1,:k+1].ravel()]=C@B
    return K[L],M[L],F[ii],R[:,ii]

def stat(n,k,h=.1,nu=.25,**kw):
    x=np.linspace(0,.5,n+1)
    K,M,F,R=model(x,x,k,h,nu,**kw)
    d=solve(K,F,assume_a='pos')
    if kw.get('ortho'):
        C,G=material(nu,True)
        return d[0]*h**3/12*(C[0,1]+2*G)*1000,abs(R[0]@d)*h**3*5
    if kw.get('clamped'):
        return d[0]*h**3*100/(12*(1-nu**2)),abs(R[0]@d)*h**3*5
    return d[0]*h**3*100,abs(R[0]@d)*h**3/2

def check():
    for r in (10,20,40,50,100):
        for f in (True,False):
            print(r,'F' if f else 'M',np.round([v for n,k in [(1,1),(2,1),(4,1),(2,2)] for v in stat(n,k,h=1/r,full=f)],4))
    for n in (1,2,4,8):
        for k in (1,2):
            if n<=4:print('clamp',n,k,np.round(stat(n,k,nu=.3,clamped=True),5))
            if n>=2:print('ortho',n,k,np.round(stat(n,k,nu=.31,ortho=True),5))
    for n,k in [(1,1),(2,1),(4,1),(1,2),(2,2),(3,2)]:
        x=np.linspace(0,.5,n+1)
        K,M,*_=model(x,x,k,.1,.25)
        print('freq',n,k,np.round(np.sqrt(eigh(K,M,eigvals_only=True))[:5]/10,5))

def fem(t,ks=5/6):
    """4 by 4 Q9 mesh of Fig. 12.5.3. Newmark average acceleration."""
    a,h=np.sqrt(2.),.2
    X=[0,.1,.2,(.2+a/2)/2,a/2];Y=[0,.1,.2,.35,.5]
    K,M,F,R=model(X,Y,2,h,.3,ks=ks,patch=True)
    lam,U=eigh(K,M)
    dt=.01
    phase=2*np.arctan(np.sqrt(lam)*dt/2)/dt
    y=U@((U.T@F/lam)[:,None]*(1-np.cos(np.outer(phase,t))))
    return np.stack([y[0]*h*a,(R[1]@y)*h*a])

def analytic(t,thin,ks=5/6,terms=25):
    """Navier series. For odd m,n only, 3 amplitudes for Mindlin, 1 for CPT."""
    a,h,c,nu=np.sqrt(2.),.2,.4,.3
    C,G=material(nu,False)
    D=C*h**3/12
    out=np.zeros((2,len(t)))
    for m in range(1,terms+1,2):
        for n in range(1,terms+1,2):
            x,y=m*np.pi/a,n*np.pi
            q=16*np.sin(x*c/2)*np.sin(y*c/2)/(a*x*y)
            if thin:
                d=D[0,0]*(x*x+y*y)**2
                w=q/d*(1-np.cos(t*np.sqrt(d/h)))
                mom=(x*x*D[0,1]+y*y*D[1,1])*w
            else:
                B=np.array([[0,-x,0],[0,0,-y],[0,y,x]])
                S=np.array([[x,1,0],[y,0,1]])
                M=np.diag([h,h**3/12,h**3/12])
                lam,U=eigh(B.T@D@B+ks*h*G*S.T@S,M)
                u=U@((q*U[0]/lam)[:,None]*(1-np.cos(np.outer(np.sqrt(lam),t))))
                w=u[0];mom=D[1]@B@u
            out[0]+=w*h*a;out[1]+=mom*12*a/h**2
    return out

# Graph readings in scan coordinates, with an independent calibration in each panel.
# These reproduce the published curves even where the modal series differs.
def graphs():
    from scipy.interpolate import PchipInterpolator
    upper=[(283,539),(296,534),(312,517),(344,480),(368,452),(393,420),(417,384),(442,353),(466,315),(493,279),(520,272),(552,292),(581,342),(613,378),(642,410),(672,466),(702,507),(730,533),(760,532),(780,508)]
    lower=[(283,1027),(291,1025),(304,1010),(314,980),(328,947),(345,932),(374,914),(402,862),(433,812),(461,775),(494,732),(512,716),(536,711),(551,724),(563,767),(581,813),(598,834),(621,825),(639,843),(672,946),(704,966),(716,977),(744,1008),(754,1009),(766,999),(781,980)]
    dashed1=[(283,539),(300,530),(320,508),(344,489),(368,460),(391,433),(420,385),(448,341),(478,326),(501,326),(525,335),(544,346),(563,364),(586,397),(611,454),(639,490),(674,519),(702,529),(721,529),(747,517),(762,496),(777,467)]
    dashed2=[(283,1027),(298,998),(319,964),(343,935),(358,920),(366,920),(379,932),(400,913),(423,890),(438,843),(446,798),(453,796),(476,817),(501,834),(516,851),(526,858),(542,835),(564,845),(584,855),(599,917),(611,949),(643,966),(659,972),(670,952),(693,958),(715,981),(737,994),(755,1008),(764,956),(780,911)]
    marks1=[(312,517),(344,480),(368,452),(393,422),(417,384),(441,354),(465,317),(496,282),(523,273),(552,294),(581,342),(612,375),(642,411),(671,463),(702,503),(731,534),(760,528)]
    marks2=[(314,980),(345,932),(374,914),(402,862),(433,813),(462,775),(494,732),(524,714),(536,712),(552,731),(580,810),(600,834),(618,829),(642,849),(671,933),(702,969),(730,989),(760,1003)]
    lines=[r'\begin{tikzpicture}[font=\scriptsize]']
    for j,(p,q,r) in enumerate([(upper,dashed1,marks1),(lower,dashed2,marks2)]):
        y0=1028 if j else 539
        scale=10 if j else 1
        def pts(data,interp=True):
            x,y=np.asarray(data).T
            t=(x-283)/59.78
            u=(y0-0.003*(x-283)-y)/147
            if interp:
                v=np.linspace(t[0],t[-1],205)
                u=PchipInterpolator(t,u)(v);t=v
            return ' '.join(f'({a:.4f},{b:.4f})' for a,b in zip(t,u))
        put=lines.append
        put(r'\begin{scope}[shift={(0,%s)},x=1.43cm,y=2.81cm]'%(-8.55*j))
        put(r'''\draw[Ink] (0,0) rectangle (8.5,2.4);
\foreach \i in {0,...,17}\draw[Guide,thin] (.5*\i,0)--++(0,.08) (.5*\i,2.4)--++(0,-.08);
\foreach \i in {0,...,8}\node[below] at (\i,0){\i.0};
\foreach \i in {0,...,24}\draw[Guide,thin] (0,.1*\i)--++(.14,0) (8.5,.1*\i)--++(-.14,0);''')
        for v in range(5):
            put(r'\node[left] at (0,%g){%s};'%(v*.5,str(v*5) if j else str(v*.5)))
        put(r'\node[rotate=90] at (-.72,1.2){Nondimensionalized %s};'%('bending moment, $\\bar M_{yy}$' if j else 'deflection, $\\bar w$'))
        put(r'\node[align=center] at (4.25,-.294){Nondimensionalized time, $\bar t$\\(%s)};'%('b' if j else 'a'))
        for style,data in [('FieldTeal,dashed,thick',q),('BodyBlue,thick',p),('only marks,ForceRed,mark=o,mark options={fill=white},mark size=2pt',r)]:
            put(r'\draw[%s] plot coordinates {%s};'%(style,pts(data,data is not r)))
        put(r'\begin{scope}[shift={(%s,0)}]'%(.4 if j else .17))
        put(r'''\draw[ForceRed,fill=white] (2.04,.71) circle[radius=2pt];
\draw[BodyBlue,thick] (1.81,.515)--(2.27,.515);
\draw[FieldTeal,thick,dashed] (1.81,.318)--(2.27,.318);
\node[right] at (2.32,.71){FEM (thick)};
\node[right] at (2.32,.515){Analytical (thick)};
\node[right] at (2.32,.318){Analytical (thin)};
\end{scope}''')
        if j:put(r'\node[align=center] at (6.68,1.975){$\Delta t=0.01$\\[4pt]$\bar M_{yy}=M_{yy}(0,0)\dfrac{12a}{q_0 h^2 b}$\\[4pt]$\bar t=t\sqrt{\dfrac E{\rho b^2}}$};')
        else:put(r'\node[align=center] at (6.68,1.847){$\bar w=w(0,0)\dfrac{Eha}{q_0b^3}$\\[4pt]$\bar t=t\sqrt{\dfrac E{\rho b^2}}$\\[4pt]$\Delta t=0.01$};')
        put(r'\end{scope}')
    lines.append(r'\end{tikzpicture}')
    Path('figures/fig-12.5.4.tex').write_text('\n'.join(lines)+'\n')

if __name__=='__main__':
    check()
    t=np.arange(831)/100
    for name,s in [('Q9',fem(t)),('SDT',analytic(t,False)),('CPT',analytic(t,True))]:
        print(name, 'peak w and Myy:', s.max(axis=1),'at',t[s.argmax(axis=1)])
    graphs()
