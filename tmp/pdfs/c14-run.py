from base import *
ls=raw.splitlines()
def row(n):return ls[n-1].removesuffix(r'\\').strip()
line(30,lambda t:t.replace(r'\[',r'\[a'))
edit(718,('x_0}^{x_n','x_a}^{x_b'))
line(52,lambda t:t.replace(' (14.2.4)',r'\hfill (14.2.4)'))
line(77,lambda t:t.replace(r'd\psi_i^e',r'd\psi_j^e'))
for i in [88,90,92,98]:line(i,vectors)
edit(720,('A_{xi}','x_a'),('A_{xb}','x_b'),('c/u','c/a'),('e^{-',r'\e^{-'),('(f^e)',r'\{f^e\}'),('$x = \\frac{1}{3}$','$x = \\frac{1}{2}$'),('Bubnov-Galerkin','Bubnov--Galerkin'))
for i in list(pages):
 if i>720:del pages[i]
from finalize import finish
finish()
