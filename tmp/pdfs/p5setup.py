from pathlib import Path
def fig(n,t,font='footnotesize'):
 Path(f'figures/fig-P5.{n}.tex').write_text(r'\begin{tikzpicture}[font=\%s]'%font+'\n'+t.strip()+'\n'+r'\end{tikzpicture}'+'\n')
def wall(x,side=1):
 return fr'''\path[support] ({x},-.49) rectangle ({x+side*.3:.3f},.49);
\draw[thick] ({x},-.49)--({x},.49);
'''
def beam(a=0,b=6,t=.13):
 return fr'\draw[profile,fill=Light] ({a},-{t}) rectangle ({b},{t});'+'\n'
def pin(x,roller=False,t=.13):
 return fr'\pic at ({x},-{t}){{'+('roller' if roller else 'pinned')+'};\n'
def dim(a,b,txt,y=-1):
 return fr'''\draw[Guide] ({a},{y-.19})--++(0,.4) ({b},{y-.19})--++(0,.4);
\draw[measure] ({a},{y})--({b},{y}) node[midway,fill=white,inner sep=1.35pt]{{{txt}}};
'''
def load(a,b,y=1.34,t=.13,n=8):
 return fr'''\draw[ForceRed] ({a},{y})--({b},{y});
\foreach \j in {{0,...,{n}}}\draw[load] ({{{a}+({b}-{a})*\j/{n}}},{y})--++(0,-{y-t:.4f});
'''
def spring(x,t=.13):
 return fr'''\draw[FieldTeal,thick] ({x},-{t})--({x},-.32) decorate[decoration={{zigzag,segment length=1.4mm,amplitude=1.25mm}}]{{--({x},-.93)}}--({x},-1.11);
\draw[Ink,thick] ({x}-.39,-1.11)--++(.78,0);
\path[support] ({x}-.39,-1.11) rectangle ++(.78,-.2);
'''
fig(6,r'''
\draw[profile,fill=Light] (-.16,0)--(.16,0)--(.16,3.27)--(2.21,3.27)--(2.21,3.59)--(-.16,3.59)--cycle;
\path[support] (-.37,0) rectangle (.37,-.22);
\draw[thick] (-.37,0)--(.37,0);
\draw[load] (2.21,4.61)--(2.21,3.59);
\node[right] at (.23,.24){A};\node[above] at (0,3.59){B};\node[right] at (2.21,3.43){C};
\draw[Guide] (-.16,0)--(-.9,0) (-.16,3.43)--(-.9,3.43) (0,3.36)--(0,2.45) (2.21,3.19)--(2.21,2.45);
\draw[measure] (-.7,0)--(-.7,3.43) node[midway,left]{$b$};
\draw[measure] (0,2.73)--(2.21,2.73) node[midway,above]{$c$};''')
fig(7,beam()+pin(0)+pin(4,True)+dim(0,4,'8 ft.',-1.15)+dim(4,6,'4 ft.',-1.15)+load(0,4)+r'''
\node[ForceRed,above] at (2,1.34){600 lb/ft.};
\draw[load] (6,2) node[above]{1000 lb}--(6,.13);
\node at (3,-1.91){$EI=6\times10^8~\mathrm{lb\cdot in.}^2$};''')
fig(8,beam()+wall(0,-1)+wall(6)+dim(0,3,'$h$')+dim(3,6,'$h$')+load(0,3,n=5)+r'''
\node[ForceRed,above] at (1.5,1.34){$q_0$};
\node at (4.53,1.12){$EI=\text{constant}$};''')
fig(9,beam(0,1.2,.17)+beam(1.2,4.8,.36)+beam(4.8,6,.17)+wall(0,-1)+wall(6)+dim(0,1.2,'4 in.')+dim(1.2,4.8,'12 in.')+dim(4.8,6,'4 in.')+load(1.2,4.8,1.23,.36)+r'''
\node[ForceRed,above] at (3,1.23){200 lb/in.};
\node at (3,2.12){Steel members ($E_s=30\times10^6\,\mathrm{psi}$)};
\node at (3,0){2 in. dia.};
\draw[Guide] (.62,.17)--(.2,.67) node[above]{1.5 in. dia.} (5.38,.17)--(5.8,.67) node[above]{1.5 in. dia.};''','scriptsize')
fig(10,beam(0,2.8,.35)+beam(2.8,5.6,.21)+wall(0,-1)+pin(5.6,True,.21)+load(0,2.8,1.12,.35)+dim(0,2.8,'12 cm',-1.26)+dim(2.8,5.6,'12 cm',-1.26)+r'''
\node at (1.4,0){3 cm dia.};
\node at (3.89,0){2 cm dia.};
\node[ForceRed,above] at (1.27,1.12){200 N/m};
\draw[load] (2.8,2.11) node[above] {1 kN}--(2.8,.35);
\draw[load] (5.6,0)++(206:.66) arc(206:-27:.66);
\node[ForceRed] at (5.6,1.02){5 kN$\cdot$m};
\node[align=center] at (5.35,2.07){Steel members\\($E_s=200$ GPa)};''','scriptsize')
fig(11,beam()+wall(0,-1)+load(0,6,n=10)+dim(0,3,'$h=5$ m')+dim(3,6,'$h=5$ m')+r'''
\draw (3,-.26) circle (.13) (2.53,-.39)--++(.94,0);
\path[support] (2.53,-.39) rectangle (3.47,-.6);
\node[ForceRed,above] at (3,1.34){$q_0=400$ N/m};
\node at (1.48,-1.64){$EI=4\times10^6~\mathrm{N\cdot m}$};''')
fig(12,beam()+pin(3,True)+load(3,6,.95,.13,9)+dim(0,3,'$h$',-1.15)+dim(3,6,'$h$',-1.15)+r'''
\draw[profile,fill=Light] (0,.14)--(0,.85)--(-.42,.85)--(-.42,1.04)--(.15,1.04)--(.15,.14)--cycle;
\draw[load] (-.42,2.29) node[left]{$F_0$}--(-.42,1.04);
\draw[Guide] (0,1.45)--(0,1.95);
\draw[Guide,->] (-1,1.72)--(-.42,1.72);
\draw[Guide,->] (.74,1.72) node[right]{$a$}--(0,1.72);
\node at (1.63,.81){$EI=\text{constant}$};
\draw[load] (6,.13)--(6,2.12) node[right]{$F_1$};
\draw[ForceRed] (4,.95)--++(.48,.37) node[right]{$q_0$};
\draw[profile,fill=Light] (-.2,-.53)--(-.2,.12)--(.2,.12)--(.2,-.53);
\node[dot] at (0,0){};
\draw[axis] (.2,0)--(2.29,0) node[right]{$x$};
\draw (-.54,-.53)--(.54,-.53);
\path[support] (-.54,-.53) rectangle (.54,-.76);
\node[align=center] at (2.88,2.93){$h=4$ m, $EI=50\times10^6~\mathrm{N\cdot m}^2$, $F_0=5$ kN\\[3pt]$F_1=2$ kN, $q_0=10^3$ N/m, $a=0.1$ m};''','scriptsize')
fig(13,beam()+pin(0)+pin(6,True)+''.join(dim(i,i+2,'5 m',-1.11) for i in [0,2,4])+r'''
\draw[ForceRed] (0,.13)--(2,1.42);
\foreach \j in {1,...,6}\draw[load] ({\j/3},{.13+1.29*\j/6})--({\j/3},.13);
\draw[measure] (2.39,.13)--(2.39,1.42);
\draw[ForceRed] (2.39,.91) to[bend right=59] (2.13,2.03) node[left]{$q_0=500$ N/m};
\draw[load] (4,1.62) node[above]{$F_0=1000$ N}--(4,.13);
\draw[axis] (0,0)--(2.77,0) node[right]{$x$};
\draw[axis] (0,-.7)--(0,-1.59) node[below]{$z,w_0$};
\node at (3,-1.87){$EI=\text{constant}$};''','scriptsize')
