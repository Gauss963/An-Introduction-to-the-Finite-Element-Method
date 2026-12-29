from base import *
edit(535,(r'\bookfig{9.2.1}',r'\bookfig{9.2.1}'))
edit(539,('x_0','s_0'),('x_1','s_1'),('x_2','s_2'))
edit(540,('L_2L_3(3L_3 - 1),','L_2L_3(3L_2 - 1),'))
edit(538,('Fig.~9.2.4(a)','Fig. 9.2.4(a)'))
edit(542,('screendipity','serendipity'),('finite elements:','finite elements.'))
edit(543,(r' & (9.2.21)',''),(r'\end{aligned}\]',r'\end{aligned}\tag{9.2.21}\]'))
block(132,135,r'''\topic{Linear ($p=1$)}
\[\begin{aligned}
\begin{bmatrix}\psi_1&\psi_3\\\psi_2&\psi_4\end{bmatrix}
&=\begin{Bmatrix}1-\dfrac{x}{a}\\[5pt]\dfrac{x}{a}\end{Bmatrix}
 \begin{Bmatrix}1-\dfrac{y}{b}&\dfrac{y}{b}\end{Bmatrix}\\
&=\begin{bmatrix}
\left(1-\dfrac{x}{a}\right)\left(1-\dfrac{y}{b}\right)&
\left(1-\dfrac{x}{a}\right)\dfrac{y}{b}\\[6pt]
\dfrac{x}{a}\left(1-\dfrac{y}{b}\right)&\dfrac{x}{a}\dfrac{y}{b}
\end{bmatrix}
\end{aligned}\tag{9.2.22}\]
\topic{Quadratic ($p=2$)}''')
line(136,lambda s:s.replace(r'\frac{\left',r'\dfrac{\left').replace(r'\frac{x',r'\dfrac{x').replace(r'\frac{y',r'\dfrac{y').replace(r' \\ \dfrac',r' \\[7pt] \dfrac'))
line(140,lambda s:r'{\small '+s+'}')
line(141,r'\topic{$p$th Order}')
line(142,vectors)
edit(546,(r' & (9.2.28)',''),(r'\end{aligned}\]',r'\end{aligned}\tag{9.2.28}\]'),('2, 3, ..., 8',r'$2,3,\ldots,8$'),('of the\n\n','of the\n'))
edit(548,(r' \tag{9.2.33}',''),(r'\end{aligned}\]',r'\end{aligned}\tag{9.2.33}\]'))
line(179,lambda s:r'{\small '+s+'}')
block(183,187,lambda s:r'{\small '+s+'}') if False else None
edit(548,(r'\[\begin{aligned}',r'{\small \[\begin{aligned}'),(r'33}\]',r'33}\]}'))
ls=raw.splitlines()
def col(n):return ls[n-1].split(' & ')[1].strip()
def txt(n):return ls[n-1].split(' & ')[0].strip()
def cell(n):return ls[n-1].split(' & ')[0].strip().removesuffix(r' \\')
rows=[r'\multicolumn{3}{l}{\bfseries Lagrange element}',
      ls[197].removesuffix(r' \\'),r'\addlinespace\emph{Quadratic} & '+col(200).replace(r'\frac{1}{2}',r'\frac{1}{4}')+r' & Corner node $i$',
      '&'+cell(201)+r' & Side node $i$, $\xi_i=0$','&'+cell(202)+r' & Side node $i$, $\eta_i=0$',
      '&'+cell(203)+r' & Interior node $i$',r'\addlinespace\multicolumn{3}{l}{\bfseries Serendipity element}',
      r'\emph{Quadratic}&'+col(207)+r' & Corner node $i$','&'+cell(208)+r' & Side node $i$, $\xi_i=0$',
      '&'+cell(209)+r' & Side node $i$, $\eta_i=0$',r'\addlinespace\multicolumn{3}{l}{\bfseries Hermite cubic element}']
for n,cnt in [(215,4),(227,3)]:
 rows+=[r'\addlinespace '+cell(n-2)+r' &\multicolumn{2}{l}{'+col(n)+'}']
 for j in range(cnt):rows+=[r'\enspace '+txt(n+j*2)+r'&\multicolumn{2}{l}{'+col(n+j*2+2)+'}']
rows+=[r'\addlinespace &\multicolumn{2}{l}{'+col(235)+'}']
block(193,238,table('9.2.1',ls[192].split(' ',1)[1].replace(r'\textsuperscript{1}',r'$^\dagger$'),'@{}lll@{}',ls[194].removesuffix(r' \\'),'\n'.join(rows),r'\footnotesize\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.34}',r'\par\smallskip\begin{minipage}{\linewidth}\footnotesize '+ls[237].replace(r'\textsuperscript{1}',r'$^\dagger$')+r'\end{minipage}'))
edit(549,('\\end{table}\n\nof', '\\end{table}\nof'))
edit(550,(r'\Omega_c',r'\Omega_e'),('element.}\n\ndimension','element.}\ndimension'))
edit(551,(r' \tag{9.3.2}',''),(r'\end{aligned}\]',r'\end{aligned}\tag{9.3.2}\]'),('Gauss-Legendre','Gauss--Legendre'),('mesh.}\n\nwhere','mesh.}\nwhere'))
edit(552,('^c','^e'),('used. (9.3.4)',r'used. \hfill(9.3.4)'))
def fracmat(s):return vectors(s).replace(r'\begin{aligned}[J]',r'\begin{aligned}{}[J]').replace(r'\frac',r'\dfrac').replace(r' \\ ',r' \\[7pt] ')
for n in (297,299,301,313):line(n,fracmat)
edit(553,(r'\end{bmatrix}',r'\end{bmatrix}^e'))
edit(555,(r'$\Omega_R$',r'$\hat\Omega_R$'),('$.}\n\nopposite','$.}\nopposite'))
for n in (336,341,346):line(n,fracmat)
edit(556,(r'\frac{1}{3}\xi',r'\frac{1}{2}\xi'),(r'= \sim \left',r'= -\left'),('dr_1',r'\dd r_1'),('dr_2',r'\dd r_2'))
line(357,fracmat(r'''\[\begin{Bmatrix} \frac{\partial\psi_i^e}{\partial x} \\ \frac{\partial\psi_i^e}{\partial y} \end{Bmatrix}
=[J]^{-1}\begin{Bmatrix} \frac{\partial\psi_i^e}{\partial \xi} \\ \frac{\partial\psi_i^e}{\partial \eta} \end{Bmatrix}
\equiv[J^*]\begin{Bmatrix} \frac{\partial\psi_i^e}{\partial \xi} \\ \frac{\partial\psi_i^e}{\partial \eta} \end{Bmatrix}\tag{9.3.17}\]'''))
edit(558,(r'\sum_{J=1}^M',r'\sum_{I=1}^M'),(r'\xi_J',r'\xi_I'),('W_J W_J','W_I W_J'),('$W_J$ and','$W_I$ and'))
edit(556,(r'\textbf{Element',r'\par\medskip\noindent\textbf{Element'))
edit(559,('system.}\n\nby','system.}\nby'),(r'\vdots & & \ddots &',r'\vdots & & &'))
hd=r'\shortstack[l]{Element\\type}&\shortstack{Maximum\\polynomial\\degree}&\shortstack{Order of\\integration\\$(r\times r)$}&\shortstack{Order of\\the\\residual}&\shortstack{Location of\\integration points$^*$\\in master element}'
rows=[name+r' $(r=%d)$ & $%d$ & $%d\times%d$ & $O(h^{%d})$ & \input{figures/fig-9.3.1-gauss%d}'%(r,2*r-2,r,r,2*r,r) for r,name in enumerate(['Constant','Linear','Quadratic','Cubic'],1)]
block(391,393,table('9.3.1',ls[390].split(' ',1)[1],'@{}lcccc@{}',hd,'\n'.join(rows),r'\footnotesize\setlength{\tabcolsep}{3pt}',r'\par\smallskip\footnotesize $^*$'+ls[392][1:]))
line(401,lambda s:r'{\small\setlength{\arraycolsep}{3.4pt}\[\begin{aligned}{}[J]&='+s[7:-2].replace(r'\frac{\partial',r'\dfrac{\partial').replace(r' \\ = ',r' \\ &= ').replace(r'\xi} \\ \dfrac',r'\xi} \\[6pt] \dfrac')+r'\end{aligned}\]}')
line(403,fracmat)
block(409,418,r'''\begin{center}
\begin{tabular}{crr}\toprule
Node & $\xi_i$ & $\eta_i$\\\midrule
1 & $-1$ & $-1$\\
2 & $1$ & $-1$\\
3 & $1$ & $1$\\
4 & $-1$ & $1$\\\bottomrule
\end{tabular}
\end{center}''')
line(435,r'''\[\begin{aligned}{}[J]&=\begin{bmatrix}\dfrac{\partial x}{\partial\xi}&\dfrac{\partial y}{\partial\xi}\\[6pt]\dfrac{\partial x}{\partial\eta}&\dfrac{\partial y}{\partial\eta}\end{bmatrix}
=\frac14\begin{bmatrix}8-2\eta&2\eta\\-2\xi&10+2\xi\end{bmatrix},\\
J&=\frac14[(4-\eta)(5+\xi)+\xi\eta]=\frac14(20+4\xi-5\eta)
\end{aligned}\]''')
edit(562,('Gauss-Legendre','Gauss--Legendre'))
line(441,r'The matrix $[J]$ transforms base vectors $\hat{\mathbf e}_x=(1,0)$ and $\hat{\mathbf e}_y=(0,1)$ in the $xy$ system to the base vectors $\hat{\mathbf e}_\xi$ and $\hat{\mathbf e}_\eta$ in the $\xi\eta$ system')
line(442,lambda s:r'{\small\setlength{\arraycolsep}{3pt}'+vectors(s)+'}')
line(444,r'\[\hat{\mathbf e}_\xi=\frac14[(8-2\eta)\hat{\mathbf e}_x+2\eta\hat{\mathbf e}_y],\qquad\hat{\mathbf e}_\eta=\frac14[-2\xi\hat{\mathbf e}_x+(10+2\xi)\hat{\mathbf e}_y]\]')
line(446,lambda s:s.replace('bmatrix','vmatrix'))
line(448,lambda s:s.replace(r'\psi_j}{\partial \eta}',r'\psi_i}{\partial \eta}',1).replace(r'\right) \left( J_{11}^* \frac{\partial \psi_i}',r'\right) \left( J_{11}^* \frac{\partial \psi_j}'))
line(452,lambda s:s.replace(r'(\xi_2, \eta_1)',r'(\xi_2, \eta_2)',1))
for i in (563,564):edit(i,('^{(0)}','^{00}'),('^{(1)}','^{11}'),('Omega_x','Omega_e'))
edit(563,('dxdy',r'\dd x\,\dd y'))
for n in (456,458,460):
 l=ls[n-1].replace('^{(0)}','^{00}').replace('^{(1)}','^{11}').replace('Omega_x','Omega_e')
 edit(564,(l,r'{\small '+l+'}'))
block(472,475,r'''\begin{center}
\begin{tabular}{cccc}\toprule
$\alpha=0^\circ$ & $\alpha=15^\circ$ & $\alpha=30^\circ$ & $\alpha=45^\circ$\\\midrule
0.3014 & 0.2972 & 0.3017 & 0.2972\\\bottomrule
\end{tabular}\par\medskip
\input{figures/fig-9.3.3-skew}
\end{center}''')
block(498,501,'')
edit(567,('Eqs.(','Eqs. ('))
block(505,509,r'''\[\begin{aligned}
\frac{\partial\psi_1}{\partial x}&=-\frac{\beta_2+\beta_3}{2A}=\frac{\beta_1}{2A},&
\frac{\partial\psi_1}{\partial y}&=-\frac{\gamma_2+\gamma_3}{2A}=\frac{\gamma_1}{2A}\\
\frac{\partial\psi_2}{\partial x}&=\frac{\beta_2}{2A},&
\frac{\partial\psi_2}{\partial y}&=\frac{\gamma_2}{2A}\\
\frac{\partial\psi_3}{\partial x}&=\frac{\beta_3}{2A},&
\frac{\partial\psi_3}{\partial y}&=\frac{\gamma_3}{2A}
\end{aligned}\tag{9.3.31}\]''')
line(517,fracmat(r'''\[\begin{Bmatrix} \frac{\partial\psi_i}{\partial x} \\ \frac{\partial\psi_i}{\partial y} \end{Bmatrix}
=[J]^{-1}\begin{Bmatrix} \frac{\partial\psi_i}{\partial L_1} \\ \frac{\partial\psi_i}{\partial L_2} \end{Bmatrix},\quad
[J]=\begin{bmatrix} \frac{\partial x}{\partial L_1}&\frac{\partial y}{\partial L_1} \\ \frac{\partial x}{\partial L_2}&\frac{\partial y}{\partial L_2} \end{bmatrix}'''))
def tri(n):return r'\input{figures/fig-9.3.2-tri%d}'%n
block(529,531,r'''\begin{table}[htbp]
\centering\tabcap{9.3.2}{Quadrature points and weights for triangular elements.}
\small\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.42}
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}llcccccc@{}}
\toprule
& &\multicolumn{4}{c}{\shortstack{Integration points\\and weights}}&&\\
\cmidrule(lr){3-6}
\shortstack[l]{Number of\\integration\\points}&\shortstack[l]{Degree of\\polynomial and\\order of the\\residual}&$L_1$&$L_2$&$L_3$&$W$&Nodes&\shortstack{Geometric\\locations}\\
\midrule
1 & $1;\ O(h^2)$ & $\frac13$ & $\frac13$ & $\frac13$ & $1$ & $a$ & \input{figures/fig-9.3.2-tri1}\\
\addlinespace
3 & $2;\ O(h^3)$ & $\begin{matrix}\frac12\\\frac12\\0\end{matrix}$ & $\begin{matrix}0\\\frac12\\\frac12\end{matrix}$ & $\begin{matrix}\frac12\\0\\\frac12\end{matrix}$ & $\begin{matrix}\frac13\\\frac13\\\frac13\end{matrix}$ & $\begin{matrix}a\\b\\c\end{matrix}$ & \input{figures/fig-9.3.2-tri3}\\
\addlinespace
4 & $3;\ O(h^4)$ & $\begin{matrix}\frac13\\0.6\\0.2\\0.2\end{matrix}$ & $\begin{matrix}\frac13\\0.2\\0.6\\0.2\end{matrix}$ & $\begin{matrix}\frac13\\0.2\\0.2\\0.6\end{matrix}$ & $\begin{matrix}-\frac{27}{48}\\\frac{25}{48}\\\frac{25}{48}\\\frac{25}{48}\end{matrix}$ & $\begin{matrix}a\\b\\c\\d\end{matrix}$ & \input{figures/fig-9.3.2-tri4}\\
\addlinespace
7 & $5;\ O(h^6)$ &
$\begin{matrix}\frac13\\\alpha_1^\dagger\\\beta_1\\\beta_1\\\alpha_2\\\beta_2\\\beta_2\end{matrix}$ &
$\begin{matrix}\frac13\\\beta_1\\\alpha_1\\\beta_1\\\beta_2\\\alpha_2\\\beta_2\end{matrix}$ &
$\begin{matrix}\frac13\\\beta_1\\\beta_1\\\alpha_1\\\beta_2\\\beta_2\\\alpha_2\end{matrix}$ &
$\begin{matrix}0.225\\{}\\W_2\\{}\\{}\\W_3\\{}\end{matrix}$ &
$\begin{matrix}a\\b\\c\\d\\e\\f\\g\end{matrix}$ & \input{figures/fig-9.3.2-tri7}\\
\bottomrule
\end{tabular*}\par\smallskip
\begin{minipage}{\linewidth}\footnotesize
$^\dagger$ $\alpha_1=0.797\,426\,985\,353,\ \beta_1=0.101\,286\,507\,323,\ \alpha_2=0.059\,715\,871\,789,\ \beta_2=0.470\,142\,064\,105$,\\
$W_2=0.125\,939\,180\,544,\qquad W_3=0.132\,394\,152\,788$.
\end{minipage}
\end{table}''')
for n in (541,542):line(n,fracmat)
edit(570,(r'\begin{aligned}&-',r'\begin{aligned} &-'),(r'\frac{1 \cdot 4 \times 38 \cdot 1}{2 \cdot 361 \cdot 3}',r'\frac12\frac{4\times38}{361}\frac13'))
edit(573,(r'\begin{enumerate}',r'\begin{enumerate}[resume]'))
for i,v in [(575,'in terms'),(576,'to have'),(577,'is the heat'),(578,'between deformable')]:edit(i,('}\n\n'+v,'}\n'+v))
edit(574,('former\n\n','former\n'))
edit(575,('midside node\n\n','midside node\n'))
def problems(a,b):
 for i in range(a,b+1):
  page(i,lambda s:re.sub(r'(?m)^(?:\\textbf\{)?(9\.\d+(?:--9\.\d+)?)\}? ',r'\\problem{\1} ',s))
  page(i,lambda s:re.sub(r'(?m)^(?:\\textbf\{)?Figure (P9\.\d+)\}?$',r'\\bookfig{\1}{}',s))
def duo(i,k,l):
 a=r'\bookfig{P9.'+str(k)+'}{}'
 b=r'\bookfig{P9.'+str(l)+'}{}'
 assert a+'\n\n'+b in pages[i]
 edit(i,(a+'\n\n'+b,r'''\begin{figure}[htbp]\centering
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P9.%s}\figcap{P9.%s}{}\end{minipage}\hfill
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P9.%s}\figcap{P9.%s}{}\end{minipage}
\end{figure}'''%(k,k,l,l)))
edit(578,(r'\section{Summary}',r'\clearpage\section{Summary}'))
edit(580,('    Answer:',r'\emph{Answer:}'))
edit(581,('Gauss-Legendre','Gauss--Legendre'))
line(732,lambda s:fracmat(s.replace(r'\left\{ dx_e \right\}',r'\begin{Bmatrix}\dd x_e \\ \dd y_e\end{Bmatrix}').replace('[J]','[T]')))
line(734,fracmat)
edit(582,('transpose of $[J]','transpose of $[T]'))
block(738,739,lambda s:fracmat(s.replace(r'\[',r'{\small\[\begin{aligned}').replace(' = ',' &= ').replace(r'\times',r'&\quad\times\left(').replace(r'\]',r'\right)\end{aligned}\]}')))
line(741,lambda s:fracmat(s).replace('bmatrix','Bmatrix',2))
edit(583,('(Continuation of Problem 9.16)',r'\emph{(Continuation of Problem 9.16)}'))
edit(584,(r'^\epsilon','^e'),('Newton-Cotes','Newton--Cotes'))
problems(579,584)
duo(580,4,6)
duo(581,8,9)
duo(581,10,12)
for i in range(579,585):
 page(i,lambda s:re.sub(r'\\bookfig\{(P9\.\d+)\}\{\}',r'\\begin{figure}[H]\\centering\\input{figures/fig-\1}\\figcap{\1}{}\\end{figure}',s))
edit(584,(r'\backsection{References',r'\clearpage\backsection{References'))
for i in list(pages):
 if i>584:del pages[i]
from finalize import finish
finish()
