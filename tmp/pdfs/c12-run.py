from base import *
block(37,38,lambda s:s.replace(r'\end{aligned}\tag{12.2.2}\]'+'\n'+r'\[u_3(x, y, z, t) =',r'\\ u_3(x, y, z, t) &=').replace(r't)\]',r't)\end{aligned}\tag{12.2.2}\]'))
def tall(s):return r'{\renewcommand{\arraystretch}{1.85}'+s.replace(r'\left[',r'\left\{').replace(r'\right]',r'\right\}')+'}'
line(42,tall)
edit(643,('inplane','in-plane'))
edit(645,(r'\mathbf{\hat{n}}',r'\hat{\mathbf n}'))
edit(646,*[(r'\hat{'+i+'}',r'\hat{\mathbf '+i+'}') for i in 'nij'])
edit(647,('M_n]_s','M_{ns}]_s'),(r'\hat{\Omega}',r'\Omega'),('parenthesis (·)',r'parenthesis $(\cdot)$'))
line(111,lambda s:tall(s.replace(r'\frac{\partial}{\partial x}, \frac{\partial}{\partial y}',r'\begin{array}{c}\frac{\partial}{\partial x}\\ \frac{\partial}{\partial y}\end{array}')))
for i in list(pages):
 if i>647:del pages[i]
from finalize import finish
finish()
