from math import *
from pathlib import Path
t=r'''% Angular displacement from (1.2.9) and forward Euler iteration (1.3.5).
% g = 32.2, ell = 2, theta(0) = pi/4, v(0) = 0.
\begin{tikzpicture}[x=2.55cm,y=1.18cm,font=\footnotesize]
\draw[Guide!40] (0,0)--(4,0);
\draw[Ink] (0,-4) rectangle (4,3);
\foreach \x in {0,.5,...,4} {
  \draw (\x,-4)--++(0,-.09) node[below] {\pgfmathprintnumber[fixed,precision=1,fixed zerofill]{\x}};
  \draw (\x,3)--++(0,.09);}
\foreach \y in {-4,...,3} {
  \draw (0,\y)--++(-.04,0) node[left] {$\y$};
  \draw (4,\y)--++(.04,0);}
\node at (2,-4.85) {Time, $t$};
\node[rotate=90] at (-.58,-.5) {Angular displacement, $\theta(t)$};
\begin{scope}
\clip (0,-4) rectangle (4,3);
'''
for j,dt in enumerate([None,.001,.025,.05]):
 pts=[]
 if not dt:pts=[(x/100,pi/4*cos(sqrt(16.1)*x/100)) for x in range(401)]
 else:
  u=pi/4;v=0
  for i in range(round(4/dt)+1):
   if i%round(.05/dt)==0:pts.append((i*dt,u))
   u,v=u+v*dt,v-dt*16.1*u
 sty=['Ink,thick','BodyBlue,mark=o','FieldTeal,mark=square','ForceRed,mark=triangle'][j]
 t+='\\draw['+sty+',mark size=1.45pt] plot coordinates {\n'
 for k,xy in enumerate(pts):
  t+='(%.3f,%.5f)'%xy
  if k%6==5:t+='\n'
 t+='\n};\n'
t+=r'''\end{scope}
\foreach \y/\colorname/\symbol/\dt in {-2/BodyBlue/o/0.001,-2.43/FieldTeal/square/0.025,-2.86/ForceRed/triangle/0.05}{
 \draw[\colorname,mark=\symbol,mark size=1.7pt] plot coordinates {(.38,\y)};
 \node[right] at (.53,\y) {$\Delta t=\dt$};}
\draw[decorate,decoration={brace,amplitude=4pt}] (1.55,-1.84)--(1.55,-3.03) node[midway,right=5pt] {Numerical};
\draw[Ink,thick] (.21,-1.57)--(.55,-1.57) node[right] {Analytical};
\end{tikzpicture}
'''
Path('figures/fig-1.3.1.tex').write_text(t)
