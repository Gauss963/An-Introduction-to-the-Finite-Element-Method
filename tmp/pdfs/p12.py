from pathlib import Path
def save(n,s):
 Path(f'figures/fig-P12.{n}.tex').write_text(r'\begin{tikzpicture}[font=\scriptsize,inner sep=2pt]'+'\n'+s.strip()+'\n\\end{tikzpicture}\n')
def load(x=0,y=3.24):
 return r'''\begin{scope}[shift={(%g,%g)}]
\draw[profile,pattern=dots,pattern color=Guide] (-2,0) rectangle (2,.14);
\draw[ForceRed] (-2,.89)--(2,.89);
\foreach \i in {-4,...,4}\draw[load] (.5*\i,.14)--(.5*\i,.89);
\draw[Guide] (-.27,.89)--(.12,1.26)node[right]{$q(x,y)=q_0$};
\end{scope}
'''%(x,y)
def dims(a,b):
 return r'''\draw[axis] (0,0)--(3.36,0)node[right]{$x$};
\draw[axis] (0,0)--(0,2.99)node[left]{$y$};
\foreach \s in {-1,1}{
\draw[measure] (2.56,0)--node[fill=white]{$%s$}(2.56,2*\s);
\draw[measure] (0,2.43)--node[fill=white]{$%s$}(2*\s,2.43);}
'''%(b,a)
square=r'''\draw[profile,fill=Light] (-2,-2) rectangle (2,2);
\foreach \s in {-1,1}\draw[guide] (1.91*\s,-2)--(1.91*\s,2);
'''
save(3,load()+square+dims('a/2','b/2')+r'''
\foreach \i in {0,1}\draw[mesh] (\i,0)--(\i,2) (0,\i)--(2,\i);
\foreach \i in {0,...,4}\foreach \j in {0,...,4}\node[dot,inner sep=1.16pt] at (.5*\i,.5*\j){};
\foreach \i in {0,1,2}\node[below] at (.5*\i,0){\the\numexpr\i+1\relax};
\node[left] at (0,1){11};\node[above right,inner sep=.8pt] at (2,2){25};
\node[below,align=center] at (0,-2.24){Simply supported at $x=\pm a/2$\\and under uniform load\\Use $2\times2$ mesh for CPT(C)};
''')
save(4,r'''
\draw[profile,pattern=dots,pattern color=Guide] (0,3.28) rectangle (4.42,3.42);
\draw[ForceRed] (0,3.42)--(4.42,4.51);
\foreach \i in {1,...,8}\draw[ForceRed,-{Stealth[length=1.15mm]}] (4.42*\i/8,3.42)--++(0,1.09*\i/8);
\draw[Guide] (1.74,3.85)--(2,4.36)node[above]{$q(x,y)=q_0\left(\dfrac xa\right)$};
\draw[profile,fill=Light] (0,-2) rectangle (4.42,2);
\path[support] (0,-2.16) rectangle (-.31,2.12);
\draw[axis] (0,0)--(5.84,0)node[right]{$x$};
\draw[axis] (0,0)--(0,2.94)node[left]{$y$};
\draw[measure] (0,2.5)--node[fill=white]{$a$}(4.42,2.5);
\foreach \s in {-1,1}{
 \draw[guide] (0,1.91*\s)--(4.42,1.91*\s);
 \draw[measure] (4.9,0)--node[fill=white]{$b$}(4.9,2*\s);}
\draw[mesh] (0,1)--(4.42,1);
\foreach \i in {0,...,4}{
 \draw[mesh] (1.105*\i,0)--(1.105*\i,2);
 \foreach \j in {0,1,2}\node[dot] at (1.105*\i,\j){};
 \node[below right] at (1.078*\i,0){\the\numexpr\i+1\relax};}
\node[above right] at (0,1){6};\node[above left] at (4.42,1){10};
\node[above right] at (4.42,2){15};
\node[align=center,below] at (2.21,-2.24){Simply supported at $y=\pm b/2$\\and under linearly varying load};
''')
for n in (5,6,9):
 a=r'''\draw[profile,thin] (-2,3.18) rectangle (2,3.34);
\foreach \s in {-1,1}{
 \path[pattern=dots,pattern color=Guide] (.57*\s,3.18) rectangle (2*\s,3.34);
'''
 if n==5:
  a+=r'''\draw[load] (.57*\s,3.34)--++(0,.81)node[above]{$Q_0$};}
'''
 else:
  a+=r'''\draw[ForceRed] (.57*\s,4.15)--(2*\s,4.15);
 \foreach \i in {0,...,COUNT}\draw[load] ({(.57+1.43*\i/COUNT)*\s},3.34)--++(0,.81);}
\node[ForceRed,above] at (SIDE,4.15){$q_0$};
'''.replace('COUNT','3' if n==9 else '5').replace('SIDE','1.18' if n==9 else '-1.18')
 if n==9:
  a+=square+dims('a','a')
  mid,outer=1.24,2
 else:
  a+=r'''\draw[profile,fill=Light] (0,0) circle(2);
\draw[guide] (0,0) circle(1.91);
\draw[axis] (0,0)--(3.06,0)node[right]{$x$};
\draw[axis] (0,0)--(0,2.98)node[left]{$y$};
'''
  mid,outer=.91,1.4142
 a+=r'''\draw[profile,fill=white] (0,0) circle(.57);
\draw[axis] (0,0)--(207:.57)node[below right,inner sep=1pt]{$b$};
\draw[Ink] (.57,0)--(0,0)--(0,.57);
\draw[mesh] (.403,.403)--(END,END) (1.28,0)--(MID,MID)--(0,1.28);
\foreach \i/\x/\y/\side in {1/.57/0/below right,2/1.28/0/below,3/2/0/below right,4/.403/.403/below left,5/MID/MID/above,6/END/END/above right,7/0/.57/left,8/0/1.28/left,9/0/2/above left}{
 \node[dot] at (\x,\y){};\node[\side] at (\x,\y){\i};}
'''.replace('MID',str(mid)).replace('END',str(outer))
 if n!=9:
  a+=r'''\draw[mesh] (2,0)--(1.4142,1.4142)--(0,2);
\draw[axis] (0,0)--node[above right]{$a$}(135:2);
'''
 cap={5:r'Simply supported at $r=a$\\and under line load at $r=b$',6:r'Simply supported at $r=a$\\and under uniform load',9:r'Simply supported at $y=\pm a/2$\\and under uniform load'}
 save(n,a+r'\node[align=center,below] at (0,-2.24){'+cap[n]+'};')
