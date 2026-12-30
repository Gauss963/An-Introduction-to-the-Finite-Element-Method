from base import *
ls=raw.splitlines()
def row(n):return ls[n-1].removesuffix(r'\\').strip()
line(30,lambda t:t.replace(r'\[',r'\[a'))
edit(718,('x_0}^{x_n','x_a}^{x_b'))
line(52,lambda t:t.replace(' (14.2.4)',r'\hfill (14.2.4)'))
line(77,lambda t:t.replace(r'd\psi_i^e',r'd\psi_j^e'))
for i in [88,90,92,98]:line(i,vectors)
edit(720,('A_{xi}','x_a'),('A_{xb}','x_b'),('c/u','c/a'),('e^{-',r'\e^{-'),('(f^e)',r'\{f^e\}'),('$x = \\frac{1}{3}$','$x = \\frac{1}{2}$'),('Bubnov-Galerkin','Bubnov--Galerkin'))
def cap(n):return row(n).split('} ',1)[1]
block(101,107,table('14.2.1',cap(101),'cccccc',row(103).replace('Bubnov-Galerkin','Bubnov--Galerkin'),row(104)+'\n'+row(106),r'\small\setlength{\tabcolsep}{5pt}'))
for n in (112,114,119,121):line(n,vectors)
edit(721,('Bubnov-Galerkin','Bubnov--Galerkin'),('Omega_i^* = (0','Omega_1^e = (0'),('Omega_i^*','Omega_2^e'),('^*','^e'),('[f^e]',r'\{f^e\}'))
edit(722,('x_b}^{x_a','x_a}^{x_b'))
edit(723,('x_0}^{x_b','x_a}^{x_b'),(r'ad\phi',r'a\dd\phi'))
rows=[]
for n in range(185,222,2):
 t=row(n).replace("u''","u'").replace('0.99930 & 0.99604','0.99390 & 0.99604')
 if n==185:t+=' & 0.00000'
 if n in (191,207):t+=' & ---'
 if n==199:t+=' & 0.40538'
 if n==215:t+=' & 0.69315'
 if t.startswith('$'):t='& '+t
 else:
  if n!=185:t=r'\addlinespace[3pt] '+t
 assert cols(t)==6
 rows.append(t)
block(182,224,table('14.2.2',cap(182),'clccccc',r'$x$ & & Exact & Collocation & Bubnov--Galerkin & Least-squares & Ritz','\n'.join(rows),r'\small\setlength{\tabcolsep}{6pt}',r'\par\smallskip\begin{minipage}{.95\linewidth}\footnotesize '+row(224)+r'\end{minipage}'))
for i in list(pages):
 if i>724:del pages[i]
from finalize import finish
finish()
