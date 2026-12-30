"""Rebuild Figs. 6.1.1 and 6.1.2. Consistent mass normalization, H=1."""
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq

out=Path(__file__).resolve().parents[1]/'figures'
def solve(n,p,bc):
    h=1/n
    if p==1:
        ke=np.array([[1,-1],[-1,1]])/h
        me=np.array([[2,1],[1,2]])*h/6
    else:
        ke=np.array([[7,-8,1],[-8,16,-8],[1,-8,7]])/(3*h)
        me=np.array([[4,2,-1],[2,16,2],[-1,2,4]])*h/30
    k=np.zeros((p*n+1,p*n+1))
    m=np.zeros_like(k)
    for j in range(n):
        r=slice(j*p,(j+1)*p+1)
        k[r,r]+=ke
        m[r,r]+=me
    if bc==2:k[-1,-1]+=1
    r=slice(1,-1 if bc==1 else None)
    lam,V=eigh(k[r,r],m[r,r])
    U=np.zeros((len(k),V.shape[1]))
    U[r]=V*np.sign(V[0])
    assert np.allclose(U.T@m@U,np.eye(len(lam)))
    assert np.allclose((k@U-(m@U)*lam)[r],0)
    return lam,U

def render(bc):
    ymax=2
    ymin=-2 if bc==1 else -1.5
    s=[r'\begin{tikzpicture}[font=\footnotesize,x=7.8cm,y=%.6fcm]'%(7.8/(ymax-ymin))]
    for y in np.arange(ymin,ymax+.01,.5):
        s.append(r'\draw[Guide!24] (0,%g)--(1,%g);\draw[Guide] (0,%g)--++(-.012,0) node[left]{$%.2f$};'%(y,y,y,y))
    for i in range(6):
        x=i/5
        s.append(r'\draw[Guide!24] (%g,%g)--(%g,2);\draw[Guide] (%g,%g)--++(0,-.045) node[below]{$%.1f$};'%(x,ymin,x,x,ymin,x))
    s+=[r'\draw[Ink] (0,%g) rectangle (1,2);'%ymin,r'\node[rotate=90] at (-.199,%g){Mode shapes, $U(x)$};'%((ymin+2)/2),
        r'\node at (.5,%g){Coordinate, $x$};'%(ymin-.46)]
    for p,n in [(2,4),(1,8)]:
        _,U=solve(n,p,bc)
        for i,col in enumerate(['BodyBlue','FieldTeal','ForceRed']):
            data=[]
            for j in range(n):
                for t in np.linspace(0,1,25 if p==2 else 2)[:-1]:
                    shape=np.array([1-t,t] if p==1 else [(1-t)*(1-2*t),4*t*(1-t),t*(2*t-1)])
                    data.append(((j+t)/n,shape@U[p*j:p*j+p+1,i]))
            data.append((1,U[-1,i]))
            style='thick' if p==2 else 'semithick,dashed,mark='+['o','diamond','triangle'][i]+',mark size=1.6pt,mark options={solid}'
            s.append(r'\draw[%s,%s] plot coordinates {'%(col,style)+' '.join('(%.6f,%.6f)'%v for v in data)+'};')
    for x,y,label,col in ([(.51,1.78,'First mode shape','BodyBlue'),(.79,-.48,'Second mode shape','FieldTeal'),(.162,-.058,'Third mode shape','ForceRed')] if bc==1 else [(.78,1.79,'First mode shape','BodyBlue'),(.435,1.79,'Second mode shape','FieldTeal'),(.142,1.79,'Third mode shape','ForceRed')]):
        s.append(r'\node[%s,align=center,inner sep=1pt] at (%s,%s){%s};'%(col,x,y,label.replace(' shape',r'\\shape')))
    for d,ls,lab in [(.81,'dashed','8 linear'),(.32,'solid','4 quadratic')]:
        s.append(r'\draw[Ink,%s] (.027,%g)--(.106,%g) node[right,align=left,inner sep=1.5pt]{%s\\elements};'%(ls,ymin+d,ymin+d,lab))
    s.append(r'\end{tikzpicture}')
    (out/f'fig-6.1.{bc}.tex').write_text('\n'.join(s)+'\n')
if __name__=='__main__':
    for bc in (1,2):
        for p in (1,2):
            for n in [2//p,4//p,8//p]:
                print(bc,n,'LQ'[p-1],solve(n,p,bc)[0].round(5))
        roots=np.array([brentq(lambda z: np.sin(z)+z*np.cos(z),(j-.5)*np.pi,j*np.pi) for j in range(1,8)]) if bc==2 else np.pi*np.arange(1,8)
        print(bc,'exact',(roots**2).round(5))
        render(bc)
