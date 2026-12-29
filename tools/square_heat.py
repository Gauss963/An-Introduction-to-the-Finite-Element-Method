"""Unit-square parabolic equation. Compare the tables and render Figs. 8.6.2–3."""
import numpy as np
from scipy.linalg import eigvalsh
from scipy.interpolate import PchipInterpolator
from pathlib import Path
from itertools import product
root=Path(__file__).resolve().parents[1]
def assemble(n,tri=True,L=1,H=1,all_fixed=False):
    m=n+1
    nodes=np.array([(i*L/n,j*H/n) for j,i in product(range(m),repeat=2)])
    K=np.zeros((m*m,m*m))
    M=K.copy()
    for j,i in product(range(n),repeat=2):
        p=j*m+i
        if tri:
            for t in ([p,p+1,p+m+1],[p+m+1,p+m,p]):
                G=np.linalg.inv(np.column_stack((np.ones(3),nodes[t])))[1:]
                K[np.ix_(t,t)]+=L*H/(2*n*n)*G.T@G
                M[np.ix_(t,t)]+=L*H/(24*n*n)*(np.ones((3,3))+np.eye(3))
        else:
            t=[p,p+1,p+m,p+m+1]
            A=np.array([[2,1],[1,2]])/6
            B=np.array([[1,-1],[-1,1]])
            M[np.ix_(t,t)]+=L*H/(n*n)*np.kron(A,A)
            K[np.ix_(t,t)]+=H/L*np.kron(A,B)+L/H*np.kron(B,A)
    free=[j*m+i for j,i in product(range(int(all_fixed),n),repeat=2)]
    return K[np.ix_(free,free)],M[np.ix_(free,free)],M[free].sum(axis=1)
def evolution(dt,alpha=.5,tri=True,t=1):
    K,M,b=assemble(4,tri)
    u=np.zeros((round(t/dt)+1,16))
    for i in range(1,len(u)):
        u[i]=np.linalg.solve(M+alpha*dt*K,(M-(1-alpha)*dt*K)@u[i-1]+dt*b)
    return u
def check():
    for tri,n in product((True,False),(1,2,4,8)):
        K,M,F=assemble(n,tri)
        vals=eigvalsh(K,M)
        print('T' if tri else 'R',n,vals[:6].round(4),'max',round(vals[-1],4))
    K,M,F=assemble(4)
    for v in [np.linalg.solve(K,F),evolution(.005)[-1]]:
        print(v.reshape(4,4).round(5))
    for tri,dt in product((True,False),(.1,.05)):
        print(tri,dt,(10*evolution(dt,tri=tri)[np.rint(np.array([.1,.2,.3,1])/dt).astype(int),:4]).round(4))
    print(evolution(.01,0,t=.12)[:,0])
if __name__=='__main__': check()
def pts(x,y):return ' '.join(f'({a:.6f},{b:.7f})' for a,b in zip(x,y,strict=True))
def stability():
    s=[r'''\begin{tikzpicture}[x=88cm,y=29cm,font=\small]
\draw[profile] (0,-.15) rectangle (.12,.15);
\foreach \i in {0,...,60}\draw[Guide,thin] (.002*\i,.15)--++(0,.003) (.002*\i,-.15)--++(0,-.003);
\foreach \i in {-30,...,30}\draw[Guide,thin] (0,.005*\i)--++(-.001,0) (.12,.005*\i)--++(.001,0);
\foreach \i in {0,...,6}{
\pgfmathsetmacro{\v}{.02*\i}
\draw (\v,.15)--++(0,.006) (\v,-.15)--++(0,-.006) node[below]{\pgfmathprintnumber[fixed,fixed zerofill,precision=2]{\v}};}
\foreach \i in {-3,...,3}{
\pgfmathsetmacro{\v}{.05*\i}
\draw (.12,\v)--++(.002,0) (0,\v)--++(-.002,0) node[left]{\pgfmathprintnumber[fixed,fixed zerofill,precision=2]{\v}};}
\node at (.06,-.183){Time, $t$};
\node[rotate=90] at (-.022,0){Temperature, $T(0,0,t)$};
\node[align=left] at (.046,.114){$4\times4$ mesh of linear triangles\\$\Delta t_{\mathrm{cri}}=0.00518$};
\draw[Guide,rounded corners=5pt] (.009,-.013) rectangle (.091,-.083);''']
    for y,dt,alpha,color,mark in [(-.048,.005,0,'BodyBlue,thick',''),(-.026,.01,.5,'FieldTeal,dash dot,thick',''),(-.07,.01,0,'ForceRed,dashed',',mark=o,mark size=1.6pt,mark options={solid}')]:
        temp=evolution(dt,alpha,t=.12)[:,0]
        if alpha==0 and dt==.01:temp=temp[:-1]
        s.append(fr'\draw[{color}{mark}] plot coordinates {{'+pts(np.arange(1,len(temp))*dt,temp[1:])+'};')
        s.append(fr'\draw[{color}] (.012,{y})--(.027,{y}) node[right,text=Ink]{{$\alpha={alpha:.1f},\ \Delta t={dt}$}};')
    s.append(r'\end{tikzpicture}')
    (root/'figures/fig-8.6.2.tex').write_text('\n'.join(s)+'\n')
def profiles():
    s=[r'\begin{tikzpicture}[font=\footnotesize]']
    temp=evolution(.005)
    for k in range(2):
        s.append(fr'\begin{{scope}}[xshift={8.06*k}cm,x=5.65cm,y=20cm]')
        s.append(r'''\draw[profile] (0,0) rectangle (1,.35);
\foreach \i in {0,...,25}\draw[Guide,thin] (.04*\i,0)--++(0,-.005) (.04*\i,.35)--++(0,.005);
\foreach \i in {0,...,35}\draw[Guide,thin] (0,.01*\i)--++(-.016,0) (1,.01*\i)--++(.016,0);
\foreach \i in {0,...,7}{\pgfmathsetmacro{\v}{.05*\i}
\draw (1,\v)--++(.033,0) (0,\v)--++(-.033,0) node[left]{\pgfmathprintnumber[fixed,fixed zerofill,precision=2]{\v}};}
\node at (.55,.333){$\Delta t=0.005,\ \alpha=0.5$};''')
        s.append(fr'''\foreach \i in {{0,...,5}}{{\pgfmathsetmacro{{\v}}{{.2*\i}}\pgfmathsetmacro{{\w}}{{{k+1}*\v}}
\draw (\v,.35)--++(0,.009) (\v,0)--++(0,-.009) node[below]{{\pgfmathprintnumber[fixed,fixed zerofill,precision={2-k}]{{\w}}}};}}''')
        s.append(r'\node[rotate=90] at (-.295,.175){Temperature, $'+(r'T(0,0,t)' if k else r'T(x,0,t_{\rm fixed})')+'$};')
        if k:
            s.append(r'''\draw[guide] (0,.30)--(1,.30);
\node[align=center] at (.5,-.056){Time, $t$\\[3pt](b)};''')
            s.append(r'\draw[BodyBlue,thick,mark=o,mark repeat=4,mark size=1.3pt] plot coordinates {'+pts(np.arange(201)*.0025,temp[:,0])+'};')
        else:
            s.append(r'\node[align=center] at (.5,-.056){Distance, $x$\\[3pt](a)};')
            for t,mark,style,x,y in [(1.,'o','BodyBlue',.28,.304),(.5,'*','FieldTeal',.33,.215),(.2,'triangle','ForceRed',.28,.14),(.1,'diamond','Guide',.21,.071),(.005,'square','Ink',.15,.031)]:
                xs=np.linspace(0,1,5)
                ys=np.r_[temp[round(t/.005),:4],0]
                f=PchipInterpolator(xs,ys)
                xx=np.linspace(0,1,49)
                s.append(fr'\draw[{style},semithick,mark={mark},mark size=1.7pt,mark repeat=12] plot coordinates {{'+pts(xx,f(xx))+'};')
                xt=x+.076
                label=r'$t='+str(t)+'$'+(' (steady state)' if t==1 else '')
                s.append(fr'\draw[{style},thin] ({xt},{f(xt):.6f})--({x},{y}) node['+('above right' if y>f(xt) else 'below')+',inner sep=1pt]{'+label+'};')
        s.append(r'\end{scope}')
    s.append(r'\end{tikzpicture}')
    (root/'figures/fig-8.6.3.tex').write_text('\n'.join(s)+'\n')
if __name__=='__main__':
    stability()
    profiles()
