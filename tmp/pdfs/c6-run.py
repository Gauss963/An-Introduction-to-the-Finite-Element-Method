from base import *
edit(304,(r'{\rho c}{k}\tag',r'{\rho c}{k}\lambda\tag'),('[A - '+r'\alpha[B]]',r'[A]-\alpha[B]'))
edit(304,(r'$[A]-\alpha[B]\{V\}',r'$([A]-\alpha[B])\{V\}'))
line(54,lambda s:vectors(s.replace(r'\left\{ C \right\}',r'\begin{Bmatrix} C \\ D\end{Bmatrix}')))
edit(306,('$i$ equals',r'$\ii$ equals'))
edit(307,('assume that $Q_1','assume that $Q_i'))
page(308,vectors)
line(173,lambda s:s.split(r'\left\{')[0]+r'\begin{Bmatrix}U_1\\U_2\\U_3\end{Bmatrix}=\begin{Bmatrix}Q_1^1\\Q_2^1+Q_1^2\\Q_2^2\end{Bmatrix}\]')
edit(309,('Q_1^l + Q_2^l','Q_2^1 + Q_1^2'),('U_1 = U_2','U_1 = U_3'),(r'\psi_2^1(x) = (2h',r'\psi_1^2(x) = (2h'),('Q_2^l','Q_2^2'),(r'\left\{ U_2 \right\}',r'\begin{Bmatrix}U_2\\U_3\end{Bmatrix}'))
line(217,r'''\[\left(\frac{1}{3}\begin{bmatrix}16&-8\\-8&7+3H\end{bmatrix}
-\lambda\frac{1}{30}\begin{bmatrix}16&2\\2&4\end{bmatrix}\right)
\begin{Bmatrix}U_2\\U_3\end{Bmatrix}=\begin{Bmatrix}0\\0\end{Bmatrix}\]''')
page(310,vectors)
line(225,lambda s:s.replace(r'\tilde{\lambda}',r'\lambda'))
for j in (227,228):line(j,lambda s:s.replace('U_1','U_3').replace('bmatrix','matrix'))
data=[]
for j in range(239,252,2):
 r=raw.splitlines()[j].removesuffix(r'\\').split('&')
 assert len(r)==8
 data.append(' & '.join(v.split('(')[0].strip() for v in r))
 data.append(' & '.join(('('+v.split('(')[1].strip() if '(' in v else '') for v in r))
block(237,255,table('6.1.1',raw.splitlines()[236].split('} ',1)[1],'lrrrrrrr',raw.splitlines()[238].removesuffix(r'\\'),'\n'.join(data),r'\small\setlength{\tabcolsep}{4pt}',r'\par\smallskip\footnotesize * The second line for each mesh corresponds to set 2 boundary conditions.'))
move(311,r'\begin{table}',r'\end{table}',311,'A comparison of the eigenvalues')
move(313,'the finite element method is always','and 6.1.2.',311,'')
page(311,lambda s:s.replace('obtained in\n\nthe','obtained in the'))
move(313,r'\bookfig{6.1.3}',r'conditions.}',313,r'\topic{Natural')
for i in range(302,314):page(i,lambda s:re.sub(r'(?<!\\)e\^\{-',r'\\e^{-',s))
def twoline(s,breakat):
 return s.replace(r'\[',r'\[\begin{aligned}{}',1).replace(' = ',' &= ',1).replace(breakat,r'\\ &\quad{}'+breakat,1).replace(r'\tag',r'\end{aligned}\tag')
line(285,lambda s:twoline(s,r'+ \left\{'))
line(293,lambda s:twoline(s,r'\quad M_').replace(r'\quad{}\quad M_{ij}^e =',r'M_{ij}^e ='))
for j,x in [(294,'a'),(295,'b')]:
 line(j,lambda s:re.sub(r'\\Big\|_\{x_.\}\^\{x_.\}',lambda m:r'\Big|_{x_'+x+'}',s))
edit(314,('x_0','x_a'),('x_h','x_b'))
line(300,lambda s:s.replace(r'\[[M^e] =',r'\[\begin{aligned}{}[M^e] &=').replace(r'\\ +',r'\\ &\quad{}+').replace(r'\tag',r'\end{aligned}\tag'))
line(316,r'''\[\left(\begin{bmatrix}[K^{11}]&[K^{12}]\\{[K^{21}]} &[K^{22}]\end{bmatrix}
-\omega^2\begin{bmatrix}[M^{11}] &[0]\\{[0]} &[M^{22}]\end{bmatrix}\right)
\begin{Bmatrix}\{W\}\\\{S\}\end{Bmatrix}=\begin{Bmatrix}\{F^1\}\\\{F^2\}\end{Bmatrix}\tag{6.1.47}\]''')
edit(315,('x_e}^{x_b}','x_a}^{x_b}'),('K_{jl}','K_{ji}'))
edit(317,('$U_1$ and $U_2$','$U_3$ and $U_4$'))
block(347,348,r'''{\small\setlength{\arraycolsep}{3.2pt}
\[\begin{aligned}
&\left(\frac{2EI}{L^3}\begin{bmatrix}6&-3L&-6&-3L\\-3L&2L^2&3L&L^2\\-6&3L&6&3L\\-3L&L^2&3L&2L^2\end{bmatrix}
-\omega^2\frac{\rho AL}{420}\begin{bmatrix}156&-22L&54&13L\\-22L&4L^2&-13L&-3L^2\\54&-13L&156&22L\\13L&-3L^2&22L&4L^2\end{bmatrix}\right.\\
&\qquad\left.{}-\omega^2\frac{\rho I}{30L}\begin{bmatrix}36&-3L&-36&-3L\\-3h&4L^2&3L&-L^2\\-36&3L&36&3L\\-3L&-L^2&3L&4L^2\end{bmatrix}\right)
\begin{Bmatrix}W_1\\\Theta_1\\W_2\\\Theta_2\end{Bmatrix}=\begin{Bmatrix}Q_1\\Q_2\\Q_3\\Q_4\end{Bmatrix}
\end{aligned}\]}''')
def slim(s):return r'{\small\setlength{\arraycolsep}{3.1pt}'+vectors(s)+'}'
for j in [353,371]:line(j,slim)
edit(318,('1 + v',r'1 + \nu'))
page(318,vectors)
for i in range(313,319):edit(i,('Euler-Bernoulli','Euler--Bernoulli')) if 'Euler-Bernoulli' in pages[i] else None
for i in list(pages):
 if i>318:del pages[i]
from finalize import finish
finish()
