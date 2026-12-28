from p5tools import *
def base(x):
 return fr'''\path[support] ({x}-.45,0) rectangle ++(.9,-.29);
\draw[Ink,thick] ({x}-.45,0)--++(.9,0);
'''
for n in [32,33]:
 fig(n,base(5.5)+(pin(0,True,0) if n==33 else '')+r'''
\draw[truss] (0,0)--(0,4.4)--(5.5,4.4)--(5.5,0);
\node[above right] at (0,0){A};\node[below right] at (0,4.4){B};
\node[below left] at (5.5,4.4){C};\node[above left] at (5.5,0){D};
\node[member] at (.46,1.18){1};\node[member] at (3.08,3.95){2};\node[member] at (5.07,1.92){3};
\node at (.39,2.87){$3I$};\node at (1.79,3.96){$5I$};\node at (5.04,3.03){$2I$};
\draw[load] (2.2,6.06) node[above]{10 kips}--(2.2,4.4);
\draw[ForceRed] (-1.08,0)--(-1.08,4.4) node[midway,above,rotate=90]{500 lb/ft.};
\foreach \j in {0,...,10}\draw[load] (-1.08,.44*\j)--++(1.08,0);
\draw[Guide] (0,4.61)--(0,5.76) (0,0)--(1.72,0);
\draw[measure] (1.08,0)--(1.08,4.4) node[midway,fill=white]{16 ft.};
\node[align=left] at (8.01,1.84){$E=30\times10^6~\mathrm{lb/in.}^2$,\\[5pt]$A=100~\mathrm{in.}^2$, $I=200~\mathrm{in.}^4$};
'''+dim(0,2.2,'8 ft.',5.36)+dim(0,5.5,'20 ft.',.62 if n==33 else -.78))
for n in [34,35]:
 fig(n,base(0)+base(4.42)+r'''
\draw[truss] (0,0)--(0,4.42)--(4.42,4.42)--(4.42,0);
\node[above right] at (0,0){A};\node[below right] at (0,4.42){B};
\node[below left] at (4.42,4.42){C};\node[above left] at (4.42,0){D};
\node[member] at (.48,2.3){1};\node[member] at (2.16,3.96){2};\node[member] at (3.94,2.3){3};
\draw[load] (-1.6,4.42) node[left]{'''+('10 kips' if n==34 else '$10^4$ lb')+r'''}--(0,4.42);
\draw[Guide] (-1.3,0)--(-.45,0);
\draw[measure] (-.94,0)--(-.94,4.42) node[midway,fill=white]{10 ft.};
\node[align=left] at (7.25,2.08){$E=30\times10^6~\mathrm{lb/in.}^2$,\\[4pt]$A=10^2~\mathrm{in.}^2$, $I_1=200~\mathrm{in.}^4$,\\[4pt]$I_2=10^2~\mathrm{in.}^4$, $I_3=200~\mathrm{in.}^4$};
'''+dim(0,4.42,'10 ft.',-.82)+(load(0,4.42,5.5,4.42,10)+r'\node[above,ForceRed] at (2.21,5.5){1000 lb/ft.};' if n==35 else '')+r'''
\draw[load] (4.42,4.42)++('''+('252' if n==34 else '126')+r''':.7) arc('''+('252' if n==34 else '126')+r''':-16:.7) node[right]{5000 lb-in.};''')
