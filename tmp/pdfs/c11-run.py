from base import *
for n in (22,68,72,76,86):line(n,vectors)
page(615,lambda s:re.sub(r'\bv(?=[_)$,])',r'\\nu',s))
S=r'\begin{Bmatrix}\sigma_{xx}\\\sigma_{yy}\\\sigma_{xy}\end{Bmatrix}'
E=r'\begin{Bmatrix}\varepsilon_{xx}\\\varepsilon_{yy}\\2\varepsilon_{xy}\end{Bmatrix}'
def C(c):
 return r'\begin{bmatrix} c_{11} & c_{12} & 0 \\ c_{12} & c_{22} & 0 \\ 0 & 0 & c_{66} \end{bmatrix}'.replace('c_',c+'_')
line(43,r'\['+E+'='+C('s')+S+r'\tag{11.2.9b}\]')
line(48,r'\['+S+'='+C(r'\hat c')+E+r'\tag{11.2.11}\]')
def join(s):
 tag=re.search(r'\\tag\{.*?\}',s)[0]
 return r'\[\begin{aligned}'+s[2:-2].replace(tag,'').replace('\\]\n\\[',r' \\ ').replace(' = ',' &= ')+r'\end{aligned}'+tag+r'\]'
block(63,64,join)
for n in [62,69]:line(n,lambda s:r'\topic{'+s+'}')
line(78,lambda s:s.replace(r'\sigma = \mathbf{C}\varepsilon',r'\bm\sigma = \mathbf{C}\bm\varepsilon'))
edit(618,('c_{ij} = c_{ij}', 'c_{ji} = c_{ij}'),(r'\bar{\sigma}',r'\bar{\bm\sigma}'))
edit(616,(r'\bookfig',r'\clearpage\bookfig'))
edit(618,(r'\begin{cases}',r'\left.\begin{aligned}'),(r'\end{cases}',r'\end{aligned}\right\}'))
block(100,101,join)
edit(619,(r'\hat{f}',r'f'))
edit(620,(r'\delta \varepsilon =',r'\delta \bm\varepsilon ='))
move(620,r'\bookfig','element.}',619,None)
edit(621,(r'h_e \left[ \frac{\partial w_2}',r'h_e \left[ c_{66}\frac{\partial w_2}'))
line(156,vectors)
line(158,lambda s:s.replace(r'\Delta &= \begin{bmatrix}',r'\Delta &= \begin{Bmatrix}').replace(r'\end{bmatrix}^T',r'\end{Bmatrix}^T'))
edit(623,(r'\epsilon =',r'\bm\varepsilon ='),(r'\sigma =',r'\bm\sigma ='),(r'$w_2 = \psi_j$',r'$w_2 = \psi_i$'))
line(167,lambda s:s.replace(r'\frac',r'\dfrac').replace(r' \\ ',r' \\[7pt] '))
line(169,r'''{\renewcommand{\arraystretch}{1.35}
\[\begin{bmatrix} [M] & [0] \\ {}[0] & [M] \end{bmatrix}
\begin{Bmatrix}\{\ddot u_x\}\\\{\ddot u_y\}\end{Bmatrix}+
\begin{bmatrix}[K^{11}] & [K^{12}] \\ {}[K^{12}]^T & [K^{22}]\end{bmatrix}
\begin{Bmatrix}\{u_x\}\\\{u_y\}\end{Bmatrix}
=\begin{Bmatrix}\{F^1\}\\\{F^2\}\end{Bmatrix}\tag{11.4.5}\]}''')
line(171,lambda s:s.replace(r', \quad F_i^2 =',r' \\ F_i^2 &='))
line(175,lambda s:s.replace(r'\check',r'\ddot').replace(r'^\epsilon','^e').replace(r' - \int',r' \\ &\quad - \int'))
block(182,183,join)
edit(624,('$i =',r'$\ii ='),(r'\hat{\mathbf{F}}_{s+1}^e',r'\hat{\mathbf{F}}_{s,s+1}^e'),(r'&= \hat{\mathbf{F}}_{s,s+1}^e',r'&= \bar{\mathbf{F}}_{s+1}^e'),(r'\hat{\mathbf{F}}^e',r'\bar{\mathbf{F}}^e'))
edit(619,('\n\n'+raw.splitlines()[120],''))
edit(620,('thickness coordinate,', 'thickness coordinate,'), (r'\subsection{Weak Form',raw.splitlines()[120]+'\n\n'+r'\subsection{Weak Form'))
edit(622,('u_x^1, u_y^1','u_x^i, u_y^i'))
edit(625,('psi_f','psi_i'),('$f_i$','$f_x$'))
line(210,lambda s:vectors(s.replace(r' \end{bmatrix}',r' \\ f_{x0}^e \\ f_{y0}^e \end{bmatrix}')))
line(212,vectors)
edit(626,('}^c','}^e'),(r'\ddots & \ddots',r' & \ddots'))
edit(626,(r'\mathbf{Q}^e = \oint_{\Gamma_s}',r'\mathbf{Q}^e = \oint_{\Gamma_s}'))
between(626,r'\[\mathbf{Q}^e',r'The first and third',r'''\[\begin{aligned}
\mathbf Q^e&=\oint_{\Gamma_e} h_e\Psi^T\begin{Bmatrix}t_n\\t_s\end{Bmatrix}\dd s\\
&=\int_{\Gamma^e_{12}} h_e\Psi^T\begin{Bmatrix}t_n\\t_s\end{Bmatrix}\dd s
+\int_{\Gamma^e_{23}} h_e\Psi^T\begin{Bmatrix}t_n\\0\end{Bmatrix}\dd s
+\int_{\Gamma^e_{31}} h_e\Psi^T\begin{Bmatrix}t_n\\t_s\end{Bmatrix}\dd s
\end{aligned}\tag{11.5.7a}\]
''')
for n in (233,235,237,239):line(n,lambda s:vectors(s).replace('1-2','3-2'))
edit(627,(r'\epsilon','e'))
edit(628,('global coefficients $K_{ij}', 'global coefficients $K_{IJ}'),(r'\begin{enumerate}',r'\begin{enumerate}[label={}]'))
edit(629,('U_3 = U_6','U_5 = U_6'),('F_5^1 + F_4^2','F_5^1 + F_3^2'))
for a,b,n in [(626,627,229),(628,628,251)]:
 t=raw.splitlines()[n-1]
 edit(a,(t,''))
 pages[a]=pages[a].rstrip()+'\n'
 pages[b]=pages[b].replace('}%\n\n','}%\n').replace('}%\n\n','}%\n')
 j=pages[b].index('\n\n',pages[b].index('}%\n'))
 pages[b]=pages[b][:j]+'\n\n'+t+pages[b][j:]
pages[620]=pages[620].replace('}%\n\n','}%\n').replace('}%\n\n','}%\n')
ls=raw.splitlines()
def cap(i):return ls[i-1].split('} ',1)[1]
def notes(t):return r'\par\smallskip\begin{minipage}{.96\linewidth}\footnotesize '+t+r'\end{minipage}'
block(292,318,table('11.7.1',cap(292),'clcl',r'''\multicolumn{2}{c}{Nodal correspondence}&\multicolumn{2}{c}{Stiffness correspondence}\\
\cmidrule(lr){1-2}\cmidrule(lr){3-4}
Global Node (DOF) & Local Node (DOF) & Global & Local''',r'''\multirow{3}{*}{1 (1, 2)} & 1 of element 1 (1, 2)&$K_{11}$&$K_{11}^1+K_{11}^2$
&&$K_{22}$&$K_{22}^1+K_{22}^2$
& 1 of element 2 (1, 2)&$K_{12}$&$K_{12}^1+K_{12}^2$
\midrule\multirow{3}{*}{2 (3, 4)}&&$K_{33}$&$K_{33}^1$
& 2 of element 1 (3, 4)&$K_{44}$&$K_{44}^1$
&&$K_{34}$&$K_{34}^1$
\midrule\multirow{3}{*}{3 (5, 6)}&&$K_{55}$&$K_{55}^2$
&3 of element 2 (5, 6)&$K_{66}$&$K_{66}^2$
&&$K_{56}$&$K_{56}^2$
\midrule\multirow{3}{*}{4 (7, 8)}&2 of element 2 (3, 4)&$K_{77}$&$K_{55}^1+K_{33}^2$
&&$K_{88}$&$K_{66}^1+K_{44}^2$
&3 of element 1 (5, 6)&$K_{78}$&$K_{56}^1+K_{34}^2$''',r'\small\setlength{\tabcolsep}{10pt}'))
line(321,r'''{\renewcommand{\arraystretch}{1.5}
\[\begin{bmatrix}
 K_{33}^1 & K_{34}^1 & K_{35}^1 & K_{36}^1\\
 K_{43}^1 & K_{44}^1 & K_{45}^1 & K_{46}^1\\
 K_{53}^1 & K_{54}^1 & K_{55}^1+K_{33}^2 & K_{56}^1+K_{34}^2\\
 K_{63}^1 & K_{64}^1 & K_{65}^1+K_{43}^2 & K_{66}^1+K_{44}^2
\end{bmatrix}
\begin{Bmatrix}U_3\\U_4\\U_7\\U_8\end{Bmatrix}
=\begin{Bmatrix}\frac{p_0 b h}{2}\\0\\\frac{p_0 b h}{2}\\0\end{Bmatrix}\tag{11.7.3}\]}''')
line(322,lambda s:s.replace(r'\rho','p').replace('$v',r'$\nu'))
line(323,vectors)
line(325,lambda s:vectors(s).replace(r'\[',r'\[\begin{aligned}').replace(' = ',' &= ').replace(r'\tag',r'\end{aligned}\tag'))
block(328,350,table('11.7.2',cap(328),'clrrrr',r'''Mesh & Material & \shortstack{$U_3$\\$(\times10^{-4})$}&\shortstack{$U_4$\\$(\times10^{-4})$}&\shortstack{$U_7$\\$(\times10^{-4})$}&\shortstack{$U_8$\\$(\times10^{-4})$}''',r'''$1\times1$ & Isotropic: & $11.291$ & $1.964$ & $10.113$ & $-1.080$
 & $E=30\times10^6$ psi & $10.853$ & $2.326$ & $10.853$ & $-2.326$
 & $\nu=0.25$ &&&&
 & $G=E/[2(1+\nu)]$ &&&&
\midrule $1\times1$ & Orthotropic: &&&&
 & $E_1=31\times10^6$ psi&&&&
 & $E_2=2.7\times10^6$ psi&$10.767$&$1.666$&$10.651$&$-1.579$
 & $G_{12}=0.75\times10^6$ psi&$10.728$&$2.675$&$10.728$&$-2.675$
 & $\nu_{12}=0.28$&&&&''',r'\small',notes(ls[349])))
def splitrows(s):
 return '\n'.join(r' & '.join(r'\shortstack{'+v.replace(' (',r'\\(')+'}' if ' (' in v else v for v in t.split('&')) for t in s.splitlines())
block(354,385,table('11.7.3',cap(354),'ccccccc',r'''& Mesh &\shortstack{$u_x(120,0)$\\$(\times10^{-4})$}&\shortstack{$u_y(120,0)$\\$(\times10^{-4})$}&$\sigma_{xx}$&$\sigma_{yy}$&$\sigma_{xy}$''',splitrows(r'''\multirow{4}{*}{Triangles}&$1\times1$&11.291&1.964&285.9 (80, 53.33)$^1$&67.42 (40, 106.7)&10.80 (80, 53.33)
&$2\times2$&11.372&2.175&294.1 (40, 26.67)&69.36 (20, 53.33)&23.20 (40, 26.67)
&$4\times4$&11.284&2.126&306.2 (20, 13.33)&69.59 (10, 26.67)&35.93 (20, 13.33)
&$16\times16$&11.179&2.014&372.5 (5, 3.33)&75.39 (2.5, 6.67)&58.90 (5, 3.33)
\midrule\multirow{4}{*}{Rectangles}&$1\times1$&10.853&2.326&277.8 (60, 80)&25.84 (60, 80)&0.0 (60, 80)
&$2\times2$&11.372&2.175&29418 (40, 26.67)&69.36 (20, 53.33)&23.20 (40, 26.67)
&$4\times4$&11.150&2.009&288.1 (15, 20)&64.77 (45, 20)&27.73 (15, 20)
&$16\times16$&11.166&1.992&339.5 (3.75, 5)&61.2 (3.75, 75)&53.14 (3.75, 5)'''),r'\footnotesize\setlength{\tabcolsep}{4pt}',notes(ls[384])).replace(r'\multirow{4}{*}',r'\multirow{6}{*}').replace(r'\arraystretch}{1.18}',r'\arraystretch}{1.5}'))
for i in list(pages):
 if i>631:del pages[i]
from finalize import finish
finish()
