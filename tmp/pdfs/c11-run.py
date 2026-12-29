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
for i in list(pages):
 if i>629:del pages[i]
from finalize import finish
finish()
