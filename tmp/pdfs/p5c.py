from p5tools import *
from patchfig import fix
for n in [14,15]:
 p=Path(f'figures/fig-P5.{n}.tex')
 s=p.read_text()
 import re
 s=re.sub(r'(?m)^\\draw\[(?:measure|Guide)\].*$' ,lambda m: r'\begin{scope}[yshift=-.52cm]'+m[0]+r'\end{scope}' if ',-1.' in m[0] and ('--++(0,.4)' in m[0] or 'measure' in m[0]) else m[0],s)
 p.write_text(s.replace('(4,-1.97)','(4,-2.42)').replace('(11.06,.15)','(11.56,.2)'))
fix('P5.17',('font=\\scriptsize','scale=.97,font=\\scriptsize'),('1.64,.49','1.37,.63'))
fig('signs',r'''
\draw[Guide,rounded corners=12pt] (-5.36,2.34) rectangle (7.18,-5.36);
\draw[axis] (-2,1.62)--(1.35,1.62) node[right]{$x$};
\draw[axis] (-2,1.62)--(-2,-.66) node[below]{$z$};
\node[align=left,anchor=west] at (-4.93,-3.01){$(x,z)$: Global coordinates\\[5pt]$(\bar x,\bar z)$: Element coordinates};
\begin{scope}[rotate=-40]
 \draw[profile,fill=Light] (0,-.18) rectangle (5,.18);
 \draw[guide] (0,0)--(5,0);
 \coordinate (B) at (5,0);
 \draw[FieldTeal,-Stealth] (-1.28,0) node[left]{$\bar u_1$}--(0,0);
 \draw[FieldTeal,-Stealth] (B)--(6.27,0) node[right]{$\bar u_4$};
 \draw[FieldTeal,-Stealth] (0,0)--(0,-1.15) node[left]{$\bar u_2$};
 \draw[FieldTeal,-Stealth] (B)--(5,-1.15) node[left]{$\bar u_5$};
 \draw[FieldTeal,-Stealth] (3.16,1.96)--(4.36,1.96) node[right]{$\bar x$};
 \draw[FieldTeal,-Stealth] (3.16,1.96)--(3.16,1.05) node[below]{$\bar z$};
 \draw[Guide] (1,.41)--(3.21,.41);
\end{scope}
\draw[Guide] (1,-.29)--(3.16,-.29);
\draw[Guide,-Stealth] (2.59,-.29) arc(0:-40:1.61) node[midway,left]{$+\theta$};
\foreach \a/\i/\j/\k in {{0,0}/1/2/3,B/4/5/6}{
 \draw[BodyBlue,-Stealth] (\a)--++(1.45,0) node[right]{$u_\i$};
 \draw[BodyBlue,-Stealth] (\a)--++(0,-1.32) node[below]{$u_\j$};
 \draw[ForceRed,-Stealth] (\a)++(-67:.64) arc(-67:186:.64);
 \draw[ForceRed] (\a)++(42:.64)--++(.55,.37) node[right]{$\bar u_\k=u_\k$};}''','small')
fig(28,r'''
\foreach \a in {0,9.34}{
 \begin{scope}[xshift=\a cm]
 \draw[profile,fill=Light] (-.16,0)--(.16,0)--(.16,3.82)--(2.4,3.82)--(2.4,4.18)--(-.16,4.18)--cycle;
 \path[support] (-.54,0) rectangle (.54,-.27);
 \draw[Ink,thick] (-.54,0)--(.54,0);
 \node[above left] at (-.14,0){A};\node[above] at (-.03,4.18){B};
 \end{scope}}
\draw[load] (2.4,5.46) node[above]{$P$}--(2.4,4.18);
\node[right] at (2.4,4){C};
\draw[Guide] (-.16,0)--(-1,0) (-.16,4)--(-1,4) (0,4)--(0,3.02) (2.4,3.72)--(2.4,3.02);
\draw[measure] (-.8,0)--(-.8,4) node[midway,left]{$b$};
\draw[measure] (0,3.26)--(2.4,3.26) node[midway,above]{$c$};
\node[member] at (.64,2){1};\node[member] at (1.25,4.68){2};
\node[align=left] at (4.72,1.78){$b=10$ ft., $c=8$ ft., $P=10^3$ lb\\[5pt]$A=10^2~\mathrm{in.}^2$, $I=10^2~\mathrm{in.}^4$\\[5pt]$E=30\times10^6$ psi};
\begin{scope}[shift={(9.34,0)}]
 \draw[guide] (0,0)--(0,4)--(2.4,4);
 \draw[axis] (-2.01,3)--(-1.03,3) node[right]{$\bar x$};
 \node[above] at (2.4,4.18){C};
 \draw[FieldTeal,very thick] (0,0)..controls(0,1.72) and (.48,2.62)..(1.27,3.54)..controls(2.1,3.32) and (2.78,2.98)..(3.46,2.52);
 \draw[Guide] (0,4.72)--(0,5.68) (1.27,2.89)--(1.27,5.68) (2.4,4.72)--(2.4,5.68) (3.46,2.52)--(3.46,5.68);
 \draw[axis] (0,5.17)--(1.27,5.17) node[midway,above]{$u_x^B$};
 \draw[axis] (2.4,5.17)--(3.46,5.17) node[midway,above]{$u_x^C$};
 \draw[Guide] (-1.04,4)--(0,4) (-1.04,3.54)--(1.27,3.54) (2.4,4)--(4.47,4) (3.46,2.52)--(4.47,2.52);
 \draw[axis] (-1.29,5.03) node[left]{$u_z^B$}--(-.74,4.73)--(-.74,4);
 \draw[axis] (-.74,2.86)--(-.74,3.54);
 \draw[axis] (4.05,4)--(4.05,2.52) node[midway,right]{$u_z^C$};
 \draw[Guide] (1.27,3.54)--++(.98,1.14) (3.46,2.52)--++(.86,-.58);
 \draw[Guide,-Stealth] (1.27,4.4) arc(90:49.12:.86); 
 \draw[Guide] (1.62,4.33)--(1.95,5.9) node[above]{$-\theta_y^B$};
 \draw[Guide,-Stealth] (4.25,2.52) arc(0:-34.08:.79) node[right]{$-\theta_y^C$};
 \node[joint] at (2.21,.92){};\node[dot] at (2.21,.92){};
 \draw[axis] (2.21,.92)--++(1.03,0) node[right]{$x$};
 \draw[axis] (2.21,.92)--++(0,-.86) node[below]{$z$};
 \draw[axis] (2.21,.92)++(-112:.52) arc(-112:148:.52);
 \node at (2.67,-.79){$y$ out of the paper};
\end{scope}''')
def base(x):
 return fr'''\path[support] ({x}-.45,0) rectangle ++(.9,-.29);
\draw[Ink,thick] ({x}-.45,0)--++(.9,0);
'''
for n in [29,31]:
 fig(n,(base(0) if n==29 else pin(0,t=0))+r'''
\draw[truss] (0,0)--(0,4.36)--(4.36,4.36);
\path[support] (4.36,3.91) rectangle (4.71,4.81);
\draw[thick] (4.36,3.91)--(4.36,4.81);
\draw[load] (2.18,5.78) node[above]{8 kips}--(2.18,4.36);
\draw[load] (-1.43,3.052) node[left]{10 kips}--(0,3.052);
\node[left] at (0,.22){A};\node[above left] at (0,4.36){B};\node[above left] at (4.36,4.36){C};
\node at (1.09,4.68){5 ft.};\node at (3.27,4.68){5 ft.};
\node[left] at (-.08,3.74){3 ft.};\node[left] at (-.08,1.52){7 ft.};
\node[member] at (.48,2.43){1};\node[member] at (1.83,3.9){2};
\node at (.6,1.33){$2EI$};\node at (.73,3.9){$EI$};
\draw[Guide] (2.42,0)--(3.73,0) (4.36,.49)--(4.36,1.76);
\draw[measure] (3.12,0)--(3.12,4.36) node[pos=.53,fill=white,right]{10 ft.};
\draw[measure] (0,.8)--(4.36,.8) node[pos=.45,above]{10 ft.};
\node[align=center] at (8.07,3.44){$EI$, $EA$ are the same\\for the two members\\[4pt]$E=30\times10^6~\mathrm{lb/in.}^2$, $\nu=0.3$\\[4pt]$A='''+('100' if n==29 else '10^2')+r'''~\mathrm{in.}^2$, $I='''+('100' if n==29 else '10^2')+r'''~\mathrm{in.}^4$};''')
fig(30,base(0)+r'''
\draw[truss] (0,0)--(3.3,3.3)--(7.7,3.3);
\path[support] (7.7,2.81) rectangle ++(.31,.98);
\draw[thick] (7.7,2.81)--(7.7,3.79);
\node[left] at (0,.23){A};\node[left] at (3.3,3.4){B};\node[below left] at (7.7,3.3){C};
\node[member] at (1,1.96){1};\node[member] at (5.36,2.79){2};
\draw[Guide] (.56,0)--(2.77,0) (3.3,3)--(3.3,-1.19);
\draw[Guide] (2.18,0) arc(0:45:2.18) node[midway,left]{$45^\circ$};
\node[ForceRed,above] at (5.5,4.45){1000 lb/ft.};
\node[align=left] at (5.72,.63){$E=30\times10^6~\mathrm{lb/in.}^2$,\\[4pt]$A=10^2~\mathrm{in.}^2$, $I=10^3~\mathrm{in.}^4$};
'''+load(3.3,7.7,4.45,3.3,9)+dim(0,3.3,'30 ft.')+dim(3.3,7.7,'40 ft.',1.96))
