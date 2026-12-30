from base import *
block(37,38,lambda s:s.replace(r'\end{aligned}\tag{12.2.2}\]'+'\n'+r'\[u_3(x, y, z, t) =',r'\\ u_3(x, y, z, t) &=').replace(r't)\]',r't)\end{aligned}\tag{12.2.2}\]'))
def tall(s):return r'{\renewcommand{\arraystretch}{1.85}'+s.replace(r'\left[',r'\left\{').replace(r'\right]',r'\right\}')+'}'
line(42,tall)
edit(643,('inplane','in-plane'))
edit(645,(r'\mathbf{\hat{n}}',r'\hat{\mathbf n}'))
edit(646,*[(r'\hat{'+i+'}',r'\hat{\mathbf '+i+'}') for i in 'nij'])
edit(647,('M_n]_s','M_{ns}]_s'),(r'\hat{\Omega}',r'\Omega'),('parenthesis (·)',r'parenthesis $(\cdot)$'))
line(111,lambda s:tall(s.replace(r'\frac{\partial}{\partial x}, \frac{\partial}{\partial y}',r'\begin{array}{c}\frac{\partial}{\partial x}\\ \frac{\partial}{\partial y}\end{array}')))
line(128,r'\[[M^e]\{\ddot{\Delta}^e\} + [K^e]\{\Delta^e\} = \{F^e\} + \{Q^e\}\tag{12.2.20}\]')
edit(648,('M_{mn}','M_{nn}'),(r'\quad (12.2.21) \end{aligned}',r'\end{aligned}\tag{12.2.21}'))
line(136,lambda s:r'{\renewcommand{\arraystretch}{1.95}'+s+'}')
line(155,lambda s:r'{\renewcommand{\arraystretch}{1.4}'+s+'}')
line(159,lambda s:s.replace('w^i(x, y) =',r'\begin{aligned}w^i(x, y) &=').replace('+ a_7',r'\\ &\quad+ a_7').replace(r'\tag',r'\end{aligned}\tag'))
line(199,lambda s:tall(s.replace(r'{c} \frac',r'{c} z\frac').replace(r'\\ \frac',r'\\ z\frac').replace(r'\right) \end{array}',r'\right) \\ \phi_x + \frac{\partial w}{\partial x}\\ \phi_y + \frac{\partial w}{\partial y} \end{array}')))
edit(653,('e_{',r'\varepsilon_{'))
for i in list(pages):
 if i>653:del pages[i]
from finalize import finish
finish()
