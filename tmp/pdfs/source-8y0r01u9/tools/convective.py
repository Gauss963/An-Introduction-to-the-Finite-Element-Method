"""Solve Example 13.4.2 using tensor-product Q4 and Q9 meshes and Robin edges."""
import numpy as np
from pathlib import Path
from itertools import product
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import PchipInterpolator
def solution(order):
    n=8//order
    h=1/n
    def shapes(t):
        if order==1:return np.array([1-t,1+t])/2,np.array([-1,1])/h
        return np.array([t*(t-1)/2,1-t*t,t*(t+1)/2]),np.array([2*t-1,-4*t,2*t+1])/h
    K=np.zeros((81,81))
    for j,i in product(range(n),repeat=2):
        ix=order*(j*9+i)+np.array([y*9+x for y,x in product(range(order+1),repeat=2)])
        for a,w in zip(*leggauss(order+1)):
            Na,Da=shapes(a)
            for b,v in zip(*leggauss(order+1)):
                Nb,Db=shapes(b)
                G=np.array([np.kron(Nb,Da),np.kron(Db,Na)])
                K[np.ix_(ix,ix)]+=12.5*h*h*w*v/4*(G.T@G)
            for on,N in [(j==0,np.kron(shapes(-1)[0],Na)),(i==n-1,np.kron(Na,shapes(1)[0]))]:
                if on:K[np.ix_(ix,ix)]+=10*h*w/2*np.outer(N,N)
    T=np.zeros(81);T[-9:]=400
    f=np.array([9*j+i for j in range(8) for i in range(1,9)])
    T[f]=np.linalg.solve(K[np.ix_(f,f)],-(K@T)[f])
    T=T.reshape(9,9)+100
    xx=[];qx=[];qy=[]
    g=leggauss(order)[0]
    for i in range(n):
        for x in g:
            ids=slice(order*i,order*i+order+1)
            xx.append((i+(x+1)/2)*h)
            qx.append(-12.5*shapes(g[0])[0]@T[:order+1,ids]@shapes(x)[1])
            qy.append(-12.5*shapes(x)[1]@T[ids,-order-1:]@shapes(g[-1])[0])
    return [(np.arange(9)/8,T[0]),(np.arange(9)/8,T[:,-1]),(np.array(xx),qx),(np.array(xx),qy)]
data=[solution(o) for o in [1,2]]
if __name__=='__main__':
    for mesh in data:
        for a,b in mesh:print(a.round(4),np.round(b,2))
def figure(flux):
    s=[r'\begin{tikzpicture}[font=\small,inner sep=2pt]']
    for side in range(2):
        k=2*flux+side
        low,high,step=[(100,200,20),(150,600,50),(-2800,1000,400),(-10000,0,1000)][k]
        x='xy'[side]
        def y(t):return (t-low)*8/(high-low)
        s+=[r'\begin{scope}[yshift=%dcm]'%(-11*side),
            r'\draw[profile] (0,0) rectangle (10.8,8);',
            r'\foreach \x in {0,...,60}\draw[Guide] (.18*\x,0)--++(0,-.08) (.18*\x,8)--++(0,.08);']
        for j in range(7):s.append(r'\draw (%g,0)--++(0,-.12)node[below]{%.1f};'%(j*1.8,j*.2))
        for v in range(low,high+1,step):
            s.append(r'\draw (0,%g)--++(-.12,0)node[left]{$%d$};\draw[Guide!18] (0,%g)--++(10.8,0);'%(y(v),v,y(v)))
        s.append(r'\node at (5.4,-.98){Distance, $%s$};\node at (5.4,-1.57){(%s)};'%(x,'ab'[side]))
        s.append(r'\node[rotate=90] at (-1.95,4){%s};'%[r'Temperature, $T(x,0)$',r'Temperature, $T(1,y)$',r'Heat flux, $q_x(x,y_0)$',r'Heat flux, $q_y(x_0,y)$'][k])
        def points(xx,yy):return ' '.join('(%.4f,%.5f)'%(9*a,y(b)) for a,b in zip(xx,yy))
        for o,(col,style) in enumerate([('BodyBlue','thick'),('ForceRed','densely dashed')]):
            xx,yy=data[o][k]; xx1=np.linspace(xx[0],xx[-1],81)
            mark='*' if o==0 else 'o'
            sz='1.35pt' if o==0 else '2.3pt'
            s.append(r'\draw[%s,%s] plot coordinates{%s};'%(col,style,points(xx1,PchipInterpolator(xx,yy)(xx1))))
            s.append(r'\draw[%s] plot[only marks,mark=%s,mark size=%s]coordinates{%s};'%(col,mark,sz,points(xx,yy)))
            a,b=[(5.7,5.73),(7.36,1.66),(.64,7.3),(.65,1.41)][k];b-=o*.56
            lab=[r'8\times8Q4',r'4\times4Q9'][o]
            if flux:lab+=r'\quad (%s_0=%s)'%('yx'[side],[['0.0625','0.05283'],['0.9375','0.9472']][side][o])
            s.append(r'\draw[%s,%s](%g,%g)--++(.85,0) node[right]{$%s$};\draw[%s]plot[only marks,mark=%s,mark size=%s]coordinates{(%g,%g)};'%(col,style,a,b,lab,col,mark,sz,a+.425,b))
        if not side:
            s.append(r'\node[align=left] at (%s){$k_x=k_y=12.5\ \mathrm{W/(m\cdot{}^\circ C)}$\\[3pt]$\beta=10\ \mathrm{W/(m^2\cdot{}^\circ C)}$};'%('2.76,5.63' if flux else '6.74,4.14'))
            s.append(r'''\begin{scope}[shift={(%s)}]
\draw[profile,fill=Light](0,0)rectangle(1.53,1.53);
\node[above]at(.765,1.53){$500^\circ\mathrm C$};
\node[left]at(0,.765){$100^\circ\mathrm C$};
\node[right]at(1.53,.765){$T_\infty=100^\circ\mathrm C$};
\node[below]at(.765,0){$T_\infty=100^\circ\mathrm C$};
\end{scope}'''%('6.24,.88' if flux else '5.52,1.06'))
        if flux:s.append(r'\node at (%s){$q_%s=-k_%s\dfrac{\partial T}{\partial %s}$};'%('2.36,2.86' if side else '1.98,4.37',x,x,x))
        s.append(r'\end{scope}')
    s.append(r'\end{tikzpicture}')
    Path('figures/fig-13.4.%d.tex'%(4+flux)).write_text('\n'.join(s)+'\n')
if __name__=='__main__':figure(0);figure(1)
