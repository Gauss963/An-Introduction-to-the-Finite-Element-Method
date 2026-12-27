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
for i in list(pages):
 if i>52:del pages[i]
from finalize import finish
finish()
