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
edit(721,(r'multiple of $\frac{1}{3}',r'multiple of $\frac{1}{2}'))
edit(724,('Q_3','Q_5'))
edit(725,('u_1^e, u_2^e, u_6^e','u_1^e, u_5^e, u_9^e'),('[u^e]',r'\{u^e\}'),(r'\textbf{The',r'\emph{The'))
edit(726,('Gauss-Legendre','Gauss--Legendre'))
hdr=r'''& & \multicolumn{4}{c}{$u(x,y)$} & \multicolumn{4}{c}{$\partial u/\partial x$}\\
\cmidrule(lr){3-6}\cmidrule(lr){7-10}
$x$ & $y$'''+2*r' & Exact & \shortstack{Bubnov--\\Galerkin} & \shortstack{Least-\\squares} & \shortstack{Col-\\location}'
t=r'''0.0 & 0.0 & 0.5894 & 0.5890 & 0.5890 & 0.5893 & 0.0000 & 0.0000 & 0.0000 & 0.0000
 & & & 0.5894 & 0.5894 & 0.5894 & & & &
0.25 & 0.0 & 0.5578 & 0.5577 & 0.5577 & 0.5578 & 0.2554 & 0.2557 & 0.2557 & 0.2557
0.50 & 0.0 & 0.4587 & 0.4584 & 0.4585 & 0.4586 & 0.5455 & 0.5444 & 0.5454 & 0.5455
 & & & 0.4587 & 0.4589 & 0.4587 & & 0.5454 & 0.5454 & 0.5456
0.75 & 0.0 & 0.2795 & 0.2794 & 0.2795 & 0.2795 & 0.9027 & 0.9018 & 0.9018 & 0.9019
1.00 & 0.00 & 0.0000 & 0.0000 & 0.0000 & 0.0000 & 1.3349 & 1.3463 & 1.3491 & 1.3507
 & & & & & & & 1.3504 & 1.3506 & 1.3506
\addlinespace 0.25 & 0.25 & 0.5283 & 0.5283 & 0.5283 & 0.5283 & 0.2383 & 0.2368 & 0.2386 & 0.2386
0.50 & 0.25 & 0.4356 & 0.4356 & 0.4356 & 0.4356 & 0.5117 & 0.5116 & 0.5116 & 0.5117
0.75 & 0.25 & 0.2667 & 0.2666 & 0.2667 & 0.2667 & 0.8551 & 0.8542 & 0.8543 & 0.8544
1.00 & 0.25 & 0.0000 & 0.0000 & 0.0000 & 0.0000 & 1.2819 & 1.2971 & 1.2974 & 1.2975
\addlinespace 0.50 & 0.50 & 0.3623 & 0.3619 & 0.3620 & 0.3623 & 0.4079 & 0.4074 & 0.4069 & 0.4072
 & & & 0.3623 & 0.3623 & 0.3623 & & 0.4079 & 0.4078 & 0.4078
0.75 & 0.50 & 0.2255 & 0.2254 & 0.2255 & 0.2255 & 0.7042 & 0.7032 & 0.7031 & 0.7034
1.00 & 0.50 & 0.0000 & 0.0000 & 0.0000 & 0.0000 & 1.1102 & 1.1158 & 1.1182 & 1.1227
 & & & & & & & 1.12448 & 1.1252 & 1.12552
\addlinespace 0.75 & 0.75 & 0.1456 & 0.1456 & 0.1456 & 0.1456 & 0.4242 & 0.4236 & 0.4231 & 0.4232'''
block(268,304,table('14.2.3',cap(268),'c'*10,hdr,t,r'\footnotesize\setlength{\tabcolsep}{4.2pt}',r'\par\smallskip\begin{minipage}{.95\linewidth}\footnotesize '+row(304)+r'\end{minipage}'))
line(330,lambda t:vectors(t).replace(r'+ \mathbf{Q}',r'+ \bar{\mathbf{Q}}'))
edit(729,('x_{ic}','x_a'),('x_{ib}','x_b'),('El}', 'EI}'))
line(343,lambda s:s.replace(r'\left\{ \mathbf{M}',r'\left\{ \mathbf{w} \\ \Theta'))
for n in [343,358]:line_text=None
edit(730,(r'\left\{',r'\begin{Bmatrix}'),(r'\right\}',r'\end{Bmatrix}'),('x_0}^{x_b','x_a}^{x_b'))
line(373,vectors)
def group(a,k):
 t=[row(n)[2:-2].split(r'\tag')[0].replace(' = ',' &= ',1)for n in [a,a+1]]
 block(a,a+1,r'\[\begin{aligned}'+' \\\\\n'.join(t)+r'\end{aligned}\tag{14.2.'+k+r'}\]')
group(362,'50b')
edit(731,('El}', 'EI}'),(' El ', ' EI '))
edit(724,('[htbp]','[H]'))
edit(727,('[htbp]','[H]'))
line(387,lambda s:re.sub(r'(\\partial ([xyz])\})',r'\1 n_\2',s))
line(391,lambda s:s.replace(r'\dd x',r'\dd \mathbf{x}'))
for n in [402,403]:line(n,lambda s:s.replace(r'\Gamma_e',r'\Gamma^e'))
line(409,lambda s:s.replace('aligned','gathered'))
line(414,lambda s:s.replace(r'\mathbf{P}','P'))
for n in [415,419,421]:line(n,vectors)
line(428,lambda s:s.replace('}_p^T','}_v^T',1))
line(447,lambda s:s.replace(r'\end{bmatrix}',r'\end{bmatrix}'+row(439)[row(439).index(r'\begin{pmatrix}'):row(439).index(r', \quad \mathbf{D}^T')]))
edit(735,('pmatrix','Bmatrix'),(r'\varepsilon =',r'\bm{\varepsilon} ='),(r'\sigma ',r'\bm{\sigma} '),(r'\mathbf{C}\varepsilon',r'\mathbf{C}\bm{\varepsilon}'))
for i in list(pages):
 if i>735:del pages[i]
from finalize import finish
finish()
