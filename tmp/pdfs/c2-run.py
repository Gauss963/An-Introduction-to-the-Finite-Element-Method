from base import *
edit(42,(r'\frac{x}{\dd x} \frac',r'x\frac'),('= & -','&= -'))
line(59,lambda s:r'{\small '+s+'}')
line(75,lambda s:s[:-1]+r'\footnote{'+raw.splitlines()[84][1:]+'}')
line(85,'')
line(88,'')
line(83,lambda s:raw.splitlines()[87]+'\n'+s)
page(43,lambda s:s.rstrip()+'\n')
edit(44,('%\n\n\n','%\n'))
for i in [43,44]:
 page(i,lambda s:s.replace(r'\hat{e}',r'\hat{\mathbf{e}}').replace(r'\hat{x}',r'\hat{\mathbf{x}}'))
edit(42,(r'{d\phi',r'{\dd\phi'))
block(142,147,'')
line(139,lambda s:raw.splitlines()[145]+'\n'+s)
edit(47,('%\n\n','%\n'),(r'\hat{n}',r'\hat{\mathbf n}'),('A General First-Order Equation:',r'\emph{A General First-Order Equation:}'),('A General Second-Order Equation:',r'\emph{A General Second-Order Equation:}'),('and initial conditions:',r'and \emph{initial conditions}:'),('equation and boundary conditions:',r'equation and \emph{boundary conditions}:'))
for n in [154,157]:
 line(n,lambda s:s.replace(r'\[\frac',r'\[a\frac'))
edit(50,(r'\int_{\Omega} \nabla  F \dd x \dd y \equiv ',''),(r'\int_{\Omega} \nabla\cdot  \mathbf{G} \dd x \dd y \equiv ',''))
edit(46,('and boundary conditions:',r'and \emph{boundary conditions}:'))
edit(50,(r'\cdot F \dd s',r'F\,\dd s'))
edit(51,(r'\oint_{\Gamma} Q',r'\int_{\Gamma} Q'))
line(299,lambda s:s.replace(r"\epsilon v \frac{\partial F}{\partial u'}",r"\epsilon v' \frac{\partial F}{\partial u'}").replace(r'\partial u^2} + \dots',r"\partial {u'}^2} + \dots"))
edit(54,('The first variation',r'The \emph{first variation}'))
line(325,lambda s:s.replace(r'\int_a^b \left[',r'\int_{\Omega} \left[').replace(r'\int_a^b Q \delta u \dd x',r'\int_{\Gamma} Q \delta u \dd s'))
line(333,lambda s:s.replace('$. A simple','$.} A simple')[:-1])
line(392,'')
line(395,r'''\[\begin{aligned}
0=\int_{\Omega}&\biggl\{\left[\frac{\partial F}{\partial u}-\frac{\partial}{\partial x}
 \left(\frac{\partial F}{\partial u_x}\right)-\frac{\partial}{\partial y}
 \left(\frac{\partial F}{\partial u_y}\right)\right]\delta u\\
 &+\left[\frac{\partial F}{\partial v}-\frac{\partial}{\partial x}
 \left(\frac{\partial F}{\partial v_x}\right)-\frac{\partial}{\partial y}
 \left(\frac{\partial F}{\partial v_y}\right)\right]\delta v\biggr\}\,\dd x\,\dd y\\
 {}+\oint_\Gamma &\left[\left(\frac{\partial F}{\partial u_x}n_x+\frac{\partial F}{\partial u_y}n_y\right)\delta u
 +\left(\frac{\partial F}{\partial v_x}n_x+\frac{\partial F}{\partial v_y}n_y\right)\delta v\right]\,\dd s
\end{aligned}\tag{2.3.26}\]''')
edit(60,('coefficient of v','coefficient of $v$'),('-Q_u','-Q_a'))
for i in list(pages):
 if i>60:del pages[i]
from finalize import finish
finish()
