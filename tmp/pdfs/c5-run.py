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
for i in list(pages):
 if i>255:del pages[i]
from finalize import finish
finish()
