from base import *
move(246,r'\bookfig{5.2.2}',r'typical element.}',245,r'\textbf{Weak Form.}')
move(247,r'\bookfig{5.2.3}',r'Deformation of a beam element.}',247,'We introduce')
edit(246,('235}%\n\n\n','235}%\n'))
edit(247,('236}%\n\n\n','236}%\n'),('x = x_d','x = x_a'),(r'(d/\dd',r'(\dd/\dd'),('I(v)','l(v)'))
line(46,lambda s:s.replace(r'\Big|_{x_{e+1}}',r'\Big|_{x_{e-1}}'))
edit(248,('I(v)','l(v)'))
line(72,vectors)
move(250,r'\bookfig{5.2.4}',r'beam element.}',249,'Recall that the Lagrange')
edit(250,('239}%\n\n\n','239}%\n'),(r', \phi_2^e =',r',\quad & \phi_2^e &='),(r', \phi_4^e =',r',\quad & \phi_4^e &='),(r', \frac',r',\qquad \frac'))
def alignrows(a,b,tag):
 def convert(s):
  v=[re.sub(r'\\tag\{.*?\}','',l[2:-2]) for l in s.splitlines()]
  return r'\[\begin{aligned}'+' \\\\\n'.join(l.replace(' =',' &=').replace(r'\quad (',r'\quad& (').replace(', \\quad \\',' ,\\quad &\\') for l in v)+r'\end{aligned}\tag{'+tag+r'}\]'
 block(a,b,convert)
alignrows(101,104,'5.2.14a')
edit(251,(r'\phi_1^e}{\dd x}',r'\phi_i^e}{\dd x}'),('2j','2i'))
edit(251,(r'\[\phi_{2i-1}',r'\[\begin{gathered}\phi_{2i-1}'),('= 1\\]\n\\[\\left( \\frac',r'= 1\\ \left( \frac'),(r'\tag{5.2.14b}',r'\end{gathered}\tag{5.2.14b}'))
move(252,r'\bookfig{5.2.6}',r'over an element.}',251,'It should be noted')
edit(252,('241}%\n\n\n','241}%\n'),('x_i}^{x_{i+1}','x_e}^{x_{e+1}'),(r'u_j^e - \int_{x_e}^{x_{e+1}}',r'u_j^e - \int_{x_e}^{x_{e-1}}'),(r'[K^e][\Delta^e]',r'[K^e]\{\Delta^e\}'),('Euler-Bernoulli','Euler--Bernoulli'))
line(129,vectors)
line(132,vectors)
line(131,lambda s:r'{\small\setlength{\arraycolsep}{3.4pt}'+s+'}')
edit(254,(r'\Delta_3^1 = \Delta_1^1',r'\Delta_3^1 = \Delta_1^2'))
line(151,lambda s:s.replace('forces acting downward',r'\emph{forces acting downward').replace('moments are positive.','moments are positive.}'))
line(156,r'''{\small\setlength{\arraycolsep}{4pt}
\newcommand{\nodegroup}[2]{\overbrace{\hspace{#1}}^{\text{Global node #2}}}
\[[K]=
\overset{\displaystyle\begin{array}{ccc}\nodegroup{56pt}{1}&\nodegroup{114pt}{2}&\nodegroup{56pt}{3}\end{array}}{
\left[\begin{array}{cccccc}
 K_{11}^1 & K_{12}^1 & K_{13}^1 & K_{14}^1 & & \\
 K_{21}^1 & K_{22}^1 & K_{23}^1 & K_{24}^1 & & \\
 K_{31}^1 & K_{32}^1 & K_{33}^1+K_{11}^2 & K_{34}^1+K_{12}^2 & K_{13}^2 & K_{14}^2\\
 K_{41}^1 & K_{42}^1 & K_{43}^1+K_{21}^2 & K_{44}^1+K_{22}^2 & K_{23}^2 & K_{24}^2\\
 & & K_{31}^2 & K_{32}^2 & K_{33}^2 & K_{34}^2\\
 & & K_{41}^2 & K_{42}^2 & K_{43}^2 & K_{44}^2
\end{array}\right]}
\begin{array}{l}\Big\}\,1\\[.45em]\Big\}\,2\\[.45em]\Big\}\,3\end{array}
\tag{5.2.24a}\]}''')
line(157,vectors)
line(166,r'''\begin{table}[htbp]\centering
\tabcap{5.2.1}{Types of commonly used support conditions for beams and frames.}
\small\renewcommand{\arraystretch}{1.15}
\newcommand{\supportcell}[2]{\begin{tabular}[t]{@{}l@{}}#1\\[4pt]\input{figures/table-5.2.1-#2}\end{tabular}}
\begin{tabular}{@{}lp{3.5cm}p{6.62cm}@{}}
\toprule
Type of support & Displacement boundary conditions & Force boundary conditions\\
\midrule
\supportcell{Free}{1}& None & All, as specified \\[6pt]
\supportcell{Pinned}{2}& $u=0$\newline $w=0$ & Moment is specified \\[6pt]
\supportcell{Roller (vertical)}{3} & $u=0$ & Transverse force and moment are specified \\[6pt]
\supportcell{Roller (horizontal)}{4} & $w=0$ & Horizontal force and bending moment are specified \\[6pt]
\supportcell{Fixed (or clamped)}{5} & $u=0$\newline $w=0$\newline $\dd w/\dd x=0$ & None specified \\[6pt]
\supportcell{Elastically restrained}{6} & \multicolumn{2}{l}{\begin{tabular}[t]{@{}l@{}}
$EI(\dd^2w/\dd x^2)+\mu\theta=M_0$, $M_0$ specified\\[2em]
$EI(\dd^3w/\dd x^3)+kw=Q_0$, $Q_0$ specified\end{tabular}}\\
\bottomrule
\end{tabular}
\end{table}''')
edit(257,('$Q^v$ and','$Q^v$, and'))
for n in [175,180,217]:line(n,vectors)
line(188,lambda s:r'{\setlength{\arraycolsep}{3.8pt}\renewcommand{\arraystretch}{1.6}'+vectors(s).replace('Q_3^1 + Q_4^1','Q_3^1 + Q_1^2')+'}')
edit(258,('Q_3^1 + Q_4^2','Q_3^1 + Q_1^2'))
page(258,vectors)
for i in list(pages):
 if i>259:del pages[i]
from finalize import finish
finish()
