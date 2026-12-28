from p5tools import *
from patchfig import fix
def roller(x,t=.13):
 return fr'''\draw ({x},-{t+.13}) circle (.13) ({x}-.41,-{t+.26})--++(.82,0);
\path[support] ({x}-.41,-{t+.26}) rectangle ++(.82,-.2);
'''
fig(14,wall(0,-1)+beam(0,3.75,.21)+beam(3.75,7.5,.105)+load(0,3.75,1.81,.21,6)+spring(7.5,.105)+dim(0,3.75,'$h$',-1.22)+dim(3.75,7.5,'$h$',-1.22)+r'''
\node at (1.875,-.61){$2EI$};\node at (5.625,-.61){$EI$};
\draw[ForceRed] (2.01,1.81)--++(-.3,.39) node[left]{$q_0$};
\draw[profile,fill=BodyBlue!33] (3.67,.21)--(3.67,1.59)--(4.38,1.59)--(4.38,1.43)--(3.83,1.43)--(3.83,.21)--cycle;
\draw[load] (4.38,3.12) node[above]{$F_0$}--(4.38,1.59);
\draw[Guide] (3.75,1.58)--(3.75,3.05);
\draw[Guide,->] (2.91,2.58)--(3.75,2.58);
\draw[Guide,->] (5.62,3.34) node[right]{$d$}--(5.14,2.58)--(4.38,2.58);
\draw[Guide] (3.83,.88)--(4.88,1.27) node[right]{Rigid loading frame};
\draw[Guide] (7.62,-.62)--(8.41,-1.52) node[right,align=left]{Linear elastic\\spring, $k$};
\node[align=center] at (11.06,.15){$h=4$ m, $EI=50\times10^6~\mathrm{N\cdot m}^2$, $k=10^6$ N/m\\[5pt]$F_0=5$ kN, $q_0=10^3$ N/m, $d=0.5$ m};''')
fig(15,wall(0,-1)+beam(0,8,.18)+load(0,4,1.42,.18,10)+spring(8,.18)+roller(4,.18)+dim(0,4,'5 m',-1.19)+dim(4,8,'5 m',-1.19)+r'''
\draw[ForceRed] (2.26,1.42)--(3.42,2.01) node[right]{1000 N/m};
\draw[load] (8,2.03) node[above]{2500 N}--(8,.18);
\draw[load] (4,-.53)++(159:1.25) arc(159:18:1.25);
\draw[ForceRed] (4.78,.56)--(5.46,1.21) node[above]{1250 N$\cdot$m};
\draw[Guide] (8.1,-.73)--(8.91,-.03) node[right,align=left]{Linear spring,\\$k=10^{-4}~EI$ (N/m)};
\node at (4,-1.97){$EI=20\times10^7~\mathrm{N\cdot m}^2$};''')
fig(16,beam()+pin(0)+roller(4.5)+load(3,6,1.11,.13,9)+''.join(dim(1.5*i,1.5*i+1.5,'5 ft.',-1.2) for i in range(4))+r'''
\node[dot] at (0,-.11){};
\draw[Guide] (-.03,-.11)--(-.86,-.65)--(-1.17,-1.3) node[below right]{Pin joint};
\draw[profile,fill=BodyBlue!32] (1.39,-.13)--(1.39,1.2)--(.72,1.2)--(.72,1.41)--(1.61,1.41)--(1.61,-.13)--cycle;
\node[align=left,right] at (1.74,1.95){Rigid\\member};
\draw[load] (.72,2.82) node[above]{1000 lb}--(.72,1.41);
\draw[Guide] (1.5,1.56)--(1.5,2.61);
\draw[measure] (.72,2.1)--(1.5,2.1) node[midway,above]{1 ft.};
\draw[ForceRed] (5.06,1.11)--(4.77,1.73) node[above]{500 lb/ft.};
\node at (3,-2.16){$EI=\text{constant}$};''','scriptsize')
fig(17,beam()+spring(6)+r'''
\path[support] (-.27,-2.04) rectangle (0,.58);
\draw[Ink,thick] (0,.58)--(0,-2.04) node[midway,left=7pt]{0};
\begin{scope}[yshift=-1.69cm]
'''+beam(0,3)+load(0,2.78,.94,.13,9)+r'''\draw[ForceRed] (.79,.94)--(1.54,-.64) node[right,fill=white,inner sep=1pt]{$q_0$};
\end{scope}
\draw[FieldTeal,thick] (3,-.13)--(3,-.36) decorate[decoration={zigzag,segment length=2mm,amplitude=1.2mm}]{--(3,-1.03)}--(3,-1.56);
\node[right] at (3.13,-.68){$k_1$};\node[right] at (6.13,-.61){$k_2$};
\foreach \a/\b/\c/\m in {3/1/2/1,6/3/4/2}{
 \draw[FieldTeal,thick,-Stealth] (\a,1.33) node[above]{$U_\b$}--(\a,0);
 \draw[FieldTeal,-Stealth] (\a,0)++(43:.87) node[right]{$U_\c$} arc(43:143:.87);
 \node at (\a-.26,.3){\m};\node[member] at (\a-1.64,.49){\m};}
\node[member] at (.71,-2.23){3};
\node at (3.29,-1.97){3};
\draw[FieldTeal,-Stealth] (3,-1.7)++(42:.65) node[right]{$U_6$} arc(42:207:.65);
\draw[FieldTeal,thick,-Stealth] (3,-1.69)--(3,-2.94) node[right]{$U_5$};
\node[align=center,Guide] (N) at (5.47,-2.29){Global node\\numbers};
\draw[Guide] (N.west)--(4.08,-2.29)--(3.48,-2.04) (N.north)--(5.28,-.34)--(5.69,.15);
'''+dim(0,3,'$L$',-3.49)+dim(3,6,'$L$',-3.49),'scriptsize')
fig(18,beam(0,5.6)+wall(0,-1)+dim(0,3.2,'8 ft.',-.94)+dim(3.2,5.6,'6 ft.',-.94)+r'''
\draw[ForceRed] plot[domain=0:3.2,samples=50] (\x,{.13+1.94*(1-\x/3.2)^2});
\foreach \x in {0,.32,...,2.56}\draw[load] (\x,{.13+1.94*(1-\x/3.2)^2})--(\x,.13);
\draw[load] (5.6,1.61) node[above]{$F_0=1000$ lb}--(5.6,.13);
\draw[Guide] (-.83,.13)--(0,.13) (-.83,2.07)--(0,2.07) (-.58,.13)--(-.58,2.07);
\draw[ForceRed] (-.58,1.14) to[bend left=63] (-.52,2.48) node[above right]{$q_0=1000$ lb/ft.};
\draw[ForceRed] (.77,1.25)--(1.66,2.11) node[right]{$q(x)=a+bx^2$};
\draw[axis] (0,0)--(2.39,0) node[right]{$x$};
\draw[axis] (0,-.53)--(0,-1.61) node[below]{$z,w_0$};
\node at (3,-1.63){$EI=\text{constant}$};''','scriptsize')
fig(19,beam(0,5)+pin(0)+pin(2.5,True)+load(0,5,1.24,.13,12)+dim(0,2.5,'$L$',-1.12)+dim(2.5,5,'$L$',-1.12)+r'''
\node[ForceRed,above] at (2.5,1.24){$q$};
\draw[FieldTeal,very thick] (5,.13)--(5,3.56);
\path[support] (4.63,3.56) rectangle (5.37,3.8);
\draw[Ink,thick] (4.63,3.56)--(5.37,3.56);
\draw[Guide] (5.22,.13)--(6.06,.13) (5.37,3.56)--(6.06,3.56);
\draw[measure] (5.89,.13)--(5.89,3.56) node[midway,right]{$h$};
\draw[FieldTeal,->] (4,2.91) node[left]{Cable}--(5,2.35);
\node[left] at (0,0){A};\node[right] at (2.77,-.38){B};\node[below] at (5.16,-.1){C};\node[left] at (5,3.31){D};''')
fig(20,beam()+wall(0,-1)+wall(6)+load(2.46,6,1.24,.13,7)+dim(0,2.46,'$a$',-.73)+dim(2.46,6,'$b$',-.73)+r'''
\draw[load] (2.46,2.19) node[above]{$F_0$}--(2.46,.14);
\draw[ForceRed] (2.77,1.24) to[bend left] (3.37,1.87) node[right]{$q_0$};
\node[joint,inner sep=3.7pt] at (2.46,0){};\node[dot] at (2.46,0){};
\draw[Guide] (2.37,.11)--(1.54,1.06) node[left]{Hinge};
\node at (.22,.43){1};\node at (2.21,.72){2};\node at (5.75,.34){3};
\foreach \x/\n in {1.9/1,4.92/2}\draw[FieldTeal] (\x,-.11)--++(-.33,-1.42) node[member]{\n};''')
fig(24,beam()+wall(0,-1)+wall(6)+load(0,6,n=13)+spring(3)+dim(0,3,'$h$',-.94)+dim(3,6,'$h$',-.94)+r'''
\node[right] at (3.14,-.49){$k$};\node[ForceRed,above] at (3,1.34){$q_0$};''')
