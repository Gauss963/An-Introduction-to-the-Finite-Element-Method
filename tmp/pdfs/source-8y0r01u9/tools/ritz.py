"""Regenerate the TikZ plots in Section 2.5 with Python 3 (standard library)."""
from math import pi, sin, cos, cosh
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'figures'

def axis(k,base,step,ylabel,xlabel):
    global body,y0,scale
    y0=base
    scale=step
    body=[r'\begin{tikzpicture}[font=\footnotesize]',
          r'\draw[Ink] (0,0) rectangle (9,9);',
          r'\foreach \t in {0,...,50}{\pgfmathsetmacro{\h}{mod(\t,10)==0?.26:.12}',
          r' \draw[Guide,thin] (.18*\t,0)--++(0,-\h) (.18*\t,9)--++(0,\h);}',
          r'\foreach \t in {0,...,'+str(k*10)+r'}{\pgfmathsetmacro{\h}{mod(\t,10)==0?.26:.12}',
          r' \draw[Guide,thin] (0,{.9*\t/'+str(k)+r'})--++(-\h,0) (9,{.9*\t/'+str(k)+r'})--++(\h,0);}',
          r'\foreach \t/\l in {0/0.0,1/0.2,2/0.4,3/0.6,4/0.8,5/1.0} \node at (1.8*\t,-.53) {$\l$};',
          r'\node[rotate=90] at (-1.77,4.5) {'+ylabel+'};',
          r'\node at (4.5,-1.13) {'+xlabel+'};']
    for j in range(k+1):
        body.append(r'\node[anchor=east] at (-.29,%.5f) {$%.2f$};'%(9*j/k,base+step*j))
    scale=9/(k*step)
def curve(f,color,n=100,mark='',style='',legend=None,title=''):
    opts=',mark='+mark+r',mark size=2.1pt,mark options={solid,very thick}' if mark else ''
    pts=['(%.4f,%.6f)'%(9*i/n,scale*(f(i/n)-y0)) for i in range(n+1)]
    body.append(r'\draw['+color+',thick,'+style+'] plot['+opts.lstrip(',')+'] coordinates {\n'+'\n'.join(' '.join(pts[i:i+5]) for i in range(0,n+1,5))+'\n};')
    if legend:
        x,y=legend
        body.append(r'\draw[%s,thick,%s] (%g,%g)--++(.61,0);'%(color,style,x,y))
        if mark:body.append(r'\draw[%s,thick] plot[only marks%s] coordinates {(%g,%g)};'%(color,opts,x+.305,y))
        body.append(r'\node[right] at (%g,%g) {%s};'%(x+.73,y,title))
def save(i,extra=''):
    (out/f'fig-2.5.{i}.tex').write_text('% Regenerate with python tools/ritz.py\n'+'\n'.join(body+[extra,r'\end{tikzpicture}','']))
axis(5,-.05,.01,r'Variable, $u(x)$',r'Coordinate, $x$')
curve(lambda x:(sin(x)+2*sin(1-x))/sin(1)+x*x-2,'Ink',legend=(3.05,8.32),title='Analytical')
curve(lambda x:-x*(1-x)*(.0952+.1005*x+.0702*x*x),'BodyBlue',10,'o','only marks',(3.05,7.8),'$N=3$')
curve(lambda x:-x*(1-x)*(10+21*x)/123,'FieldTeal',10,'diamond','densely dotted',(3.05,7.28),'$N=2$')
curve(lambda x:-x*(1-x)/6,'ForceRed',10,'triangle','dashed',(3.05,6.76),'$N=1$')
save(1,r'\draw[decorate,decoration={brace,amplitude=3pt}] (5.18,8.03)--(5.18,6.52) node[midway,right=4pt,align=center] {Ritz\\solution};')

def exact(x):
    # Eq. (2.5.40), g0/k = 1 and y = 0
    return .5+2*sum((-1)**n*cosh(a*x)/(a**3*cosh(a)) for n in range(1,51) for a in [(n-.5)*pi])
def trig(n,x):
    # Eqs. (2.5.34) and (2.5.36)
    alpha=[(i+.5)*pi for i in range(n)]
    return sum(4*sin(i)*sin(j)*cos(i*x)/(i*j*(i*i+j*j)) for i in alpha for j in alpha)
axis(7,0,.05,r'Temperature, $T(x,0)$',r'Distance, $x$')
curve(lambda x:5*(1-x*x)/16,'Guide',10,'*','densely dotted',(.49,3.05),'Ritz solution (2.5.39)')
curve(exact,'Ink',legend=(.49,2.49),title='Analytical')
# At x=0, the triangle is 0.3285 (one term) and the circle 0.2968 (nine terms).
for n,mark,color,style in [(3,'o','BodyBlue','only marks'),(2,'diamond','FieldTeal','densely dotted'),(1,'triangle','ForceRed','dashed')]:
    curve(lambda x:trig(n,x),color,10,mark,style,(.49,.28+.55*n),'$N=%d$'%n+(' (%d)'%(n*n) if n>1 else ''))
save(2,r'''\draw[decorate,decoration={brace,amplitude=3pt}] (3.02,2.12)--(3.02,.64) node[midway,right=4pt] {Ritz solution (2.5.34)};
\begin{scope}[shift={(6.05,6.77)},font=\scriptsize]
\draw[profile,fill=Light] (0,0) rectangle (1.46,1.46);
\draw[axis] (0,0)--(2.07,0) node[right] {$x$};
\draw[axis] (0,0)--(0,2.02) node[left] {$y$};
\node[left] at (0,1.46) {$1$};
\node[below] at (1.46,0) {$1$};
\draw[Guide] (.89,1.46) to[bend left] (1.37,1.75) node[right] {$T=0$} (1.46,.88) to[bend right] (1.84,1.5);
\draw[Guide] (0,.44)--(-.25,.78) node[left] {$\dfrac{\partial T}{\partial x}=0$};
\draw[Guide] (1.05,0)--(.76,-.29) node[below] {$\dfrac{\partial T}{\partial y}=0$};
\end{scope}''')
axis(10,-.5,.1,r'Mode shape, $U_2^{(i)}$',r'Distance, $x$')
body.append(r'\draw[Guide,thin] (0,4.5)--(9,4.5);')
curve(lambda x:x-.6399*x*x,'BodyBlue')
curve(lambda x:x-1.4207*x*x,'ForceRed',style='dashed')
save(4,r'''\draw[BodyBlue] (8.6,7.84)--(8.02,7.22) node[below left] {Mode shape 1, $U_2^{(1)}(x)$};
\draw[ForceRed] (8.53,1.54)--(7.9,1.07) node[below left] {Mode shape 2, $U_2^{(2)}(x)$};
\node at (2.4,1.88) {\resizebox{4cm}{!}{\input{figures/fig-2.5.3}}};''')
