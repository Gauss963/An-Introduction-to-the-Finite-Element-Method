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
ls=raw.splitlines()
rows='\n'.join(ls[n-1].removesuffix(r'\\').strip().replace(r'\textsuperscript{†}',r'$^\dagger$' if n<413 else r'$^\ddagger$') for n in range(397,414,2))
block(392,418,table('6.1.2',ls[391].split('} ',1)[1],'lrrrrrrrr',r'''&\multicolumn{4}{c}{$L/H=100$}&\multicolumn{4}{c}{$L/H=10$}\\
\cmidrule(lr){2-5}\cmidrule(lr){6-9}
Mesh & '''+ls[395].removesuffix(r'\\'),rows,r'\small\setlength{\tabcolsep}{4.3pt}',r'''
\par\smallskip
\begin{minipage}{.94\linewidth}\footnotesize
$^\dagger$ Rotary inertia is included (Exact).\\
$^\ddagger$ Rotary inertia is neglected; the results are independent of the ratio $L/H$ (Exact).
\end{minipage}'''))
move(319,r'\begin{table}',r'\end{table}',319,'The frequencies obtained')
page(319,lambda s:s.rstrip()+'\n')
edit(319,('$v',r'$\nu'),('3,46','3.46'),('3,44','3.44'),('Euler-Bernoulli','Euler--Bernoulli'))
edit(320,(r'\frac{BH}{6}',r'BH\frac56'))
line(433,r'\topic{\emph{EBT}}')
move(321,r'\bookfig{6.1.6}',r'(d) Clamped-free.}',320,'The study of buckling')
page(321,lambda s:s.replace('%\n\n\n','%\n'))
line(447,lambda s:r'{\renewcommand{\arraystretch}{1.55}'+s.replace(r'\left\{ \begin{pmatrix}',r'\begin{Bmatrix}').replace('pmatrix','Bmatrix').replace(r'\right.', '').replace(r'\frac',r'\dfrac')+'}')
edit(322,('\nTBT\n','\n'+r'\topic{\emph{TBT}}'+'\n'))
line(462,r'''\[\left(\begin{bmatrix}[K^{11}]&[K^{12}]\\{[K^{12}]}^{\mathrm{T}} &[K^{22}]\end{bmatrix}
-N^0\begin{bmatrix}[G] &[0]\\{[0]} &[0]\end{bmatrix}\right)
\begin{Bmatrix}\{W^e\}\\\{S^e\}\end{Bmatrix}=\begin{Bmatrix}\{V^e\}\\\{M^e\}\end{Bmatrix}\tag{6.1.54a}\]''')
edit(322,('x_0','x_a'))
for i in [323]:edit(i,('Euler-Bernoulli','Euler--Bernoulli'))
def assemble(A,B):
 return r'''{\small\setlength{\arraycolsep}{3pt}
\[\begin{aligned}
&\left('''+A+r'''\right.\\
&\quad\left.{}-'''+B+r'''\right)
\begin{Bmatrix}U_1\\U_2\\U_3\\U_4\\U_5\\U_6\end{Bmatrix}=
\begin{Bmatrix}Q_1^1\\Q_2^1\\Q_3^1+Q_1^2\\Q_4^1+Q_2^2\\Q_3^2\\Q_4^2\end{Bmatrix}
\end{aligned}\]}'''
line(481,assemble(r'''\frac{2EI}{h^3}\begin{bmatrix}
6&-3h&-6&-3h&0&0\\-3h&2h^2&3h&h^2&0&0\\
-6&3h&6+6&3h-3h&-6&-3h\\-3h&h^2&3h-3h&2h^2+2h^2&3h&h^2\\0&0&-6&3h&6&3h\\0&0&-3h&h^2&3h&2h^2
\end{bmatrix}''',ls[480].split(r'\\ - \frac{N^0}')[1].split(r' \left(')[0].join([r'\frac{N^0}',''])))
edit(324,('U_1 = U_2 = U_3','U_1 = U_2 = U_5'))
a,b=ls[497].split(r' \right)')[0].removeprefix(r'\[\left( ').split(r' - \frac{N^0}')
line(498,assemble(a.replace(r'\Xi_3',r'\Xi_2'),r'\frac{N^0}'+b))
line(490,vectors)
line(502,slim)
line(510,lambda s:s.replace('aligned','gathered').replace('&=', '=').replace(r'\\ [K',r'\\{} [K').replace('^T',r'^{\mathrm{T}}'))
edit(325,('^c','^e'))
line(534,r'\[\text{compute}\quad\{u\}_{s+1}\quad\text{using}\quad\{u\}_s,\ \{u\}_{s-1},\ \ldots\]')
edit(327,('Euler-Bernoulli','Euler--Bernoulli'),(r'\begin{enumerate}',r'\begin{enumerate}[label=(\emph{\alph*})]'),*[(r'\item ('+a+')',r'\item') for a in 'abcd'])
edit(328,('x_0','x_a'),('(u_j^e)^e','(u_j^s)^e'))
line(581,r'\[[K]\{u\} + [M^1]\{\dot{u}\} + [M^2]\{\ddot{u}\} = \{F\}\tag{6.2.7a}\]')
line(594,lambda s:s.replace(r'\[',r'\[a'))
edit(329,('e^{-kt}',r'\e^{-kt}'),(r'e^{k\tau}',r'\e^{k\tau}'))
line(612,lambda s:s.replace(r'- \dot{u}',r'- u'))
line(643,lambda s:s.split(r'\left\{')[0]+r'\begin{Bmatrix}u_s\\u_{s+1}\end{Bmatrix}=\frac{\Delta t}{6}\begin{Bmatrix}f_s\\2f_{s+1}\end{Bmatrix}\tag{6.2.16}\]')
line(659,lambda s:r'{\small'+s.replace(' (conditionally stable); order',' (conditionally}\\\n'.replace('\\','')+r'\\ &\text{stable); order')+'}')
edit(332,('Crank-Nicolson','Crank--Nicolson'),(r'[M]\{u\}',r'[M]\{\dot u\}'))
line(678,lambda s:s.replace(r'\{M\}','[M]'))
line(680,lambda s:s.replace(r'\[',r'\[\begin{aligned}&').replace(' = [M]',r'\\&\qquad=[M]').replace(r'\]',r'\end{aligned}\]'))
line(684,lambda s:s.replace('aligned','gathered').replace('&=','=').replace('& ',r'\quad ').replace('gathered} [',r'gathered}{}['))
line(702,lambda s:s.replace('[[[M]','[([M]').replace('[K]]','[K])'))
def dots(n,order):
 def change(s):
  it=iter(order)
  t=re.sub(r'\\(?:hat|ddot|dot)\{u\}',lambda m:'\\'+'d'*int(next(it))+'ot{u}',s)
  assert next(it,None)==None,n
  return t
 line(n,change)
dots(713,'1')
dots(734,'112')
edit(335,('s+a}',r's+\alpha}'))
block(740,750,r'''{\small
\[\begin{array}{lll}
'''+ ' \\\\\n'.join(a.split('$')[1].replace(r'\quad',' & ')+r' & \text{'+a.split('$')[2].strip()+'}' for a in ls[740:750:2])+r'''
\end{array}\tag{6.2.30}\]}''')
edit(336,('text{eri}','text{cri}'))
dots(758,'21')
dots(759,'112')
dots(763,'1')
dots(765,'12')
dots(767,'1')
edit(336,('(b)_s',r'\{b\}_s'))
line(636,lambda s:s.replace('t_s, t_{s+',r't_s,\allowbreak t_{s+').replace(')}, t_{s+',r')},\allowbreak t_{s+').replace(r')}, \dots',r')},\allowbreak \dots'))
edit(336,('stable) (6.2.30)','stable)'),(r'\begin{array}{lll}',r'\renewcommand{\arraystretch}{1.26}\begin{array}{lll}'))
for j,seq in [(770,'1'),(773,'1212'),(776,'122'),(777,'21'),(778,'12'),(779,'2121122')]:dots(j,seq)
edit(337,(r'[\hat{F}]',r'\{\hat{F}\}'),('following/time','following time'),('^c','^e'),(r'\langle U_I \rangle','(U_I)'),('{j=1}','{J=1}'),('U_j','U_J'))
edit(338,(r'\\ [M^e]',r'\\{} [M^e]'),(r'/ \int_{x_a}^{x_b} \int',r'\Big/ \sum_{i=1}^n \int'))
line(816,vectors)
edit(339,('^*','^1'))
edit(339,(r'[M^1][\dot{u}] + [K^1][u] = \{Q^1\}',r'[M^e]\{\dot u\} + [K^e]\{u\} = \{Q^e\}'))
line(848,lambda s:twoline(s,r'+ \Delta t ('))
block(852,853,r'''{\renewcommand{\arraystretch}{1.65}
\[\begin{aligned}
&'''+vectors(ls[851][2:-3]).replace(' = ',r'\\&\qquad = ')+r'_s '+vectors(ls[852][2:-2])+r'''
\end{aligned}\]}''')
page(340,vectors)
edit(340,(r'\epsilon','e'),('x_0','x_a'),('x_h','x_b'))
edit(340,(r'\{Q^e\}_s)\]',r'\{Q^e\}_s)\end{aligned}\]'))
line(875,lambda s:r'{\renewcommand{\arraystretch}{1.67}\[\begin{aligned}&'+vectors(s)[2:-3].replace(' = ',r'\\&\qquad = ')+r'_s\end{aligned}\]}')
line(877,lambda s:vectors(s).replace(r'\end{Bmatrix},',r'\end{Bmatrix}_s,'))
edit(341,('t_{cn}',r't_{\text{cri}}'),('_{t+1}','_{s+1}'),(')_t',')_s'),('Crank-Nicolson','Crank--Nicolson'))
edit(342,('Crank-Nicolson','Crank--Nicolson'),('t_{cri}',r't_{\text{cri}}'))
page(342,vectors)
def getrows(a,b):
 return '\n'.join(ls[n-1].removesuffix(r'\\').strip() for n in range(a,b+1,2))
block(894,940,table('6.2.1',ls[893].split('} ',1)[1],'r'*11,r'''&$\alpha=0$&$\alpha=1$&\multicolumn{8}{c}{$\alpha=0.5$}\\
\cmidrule(lr){4-11}
$t$&1L&1L&1L&2L&4L&4L&1Q&2Q&4Q&Exact''',getrows(899,939),r'\footnotesize\setlength{\tabcolsep}{3.35pt}'))
edit(343,(r'\quad (6.2.53\dd )',r'\tag{6.2.53d}'))
def beam(s):
 s=vectors(s.replace(r'\tilde{U}',r'\ddot{U}').replace('^5','^e' if 'Delta' in s else '^1').replace(r'\frac{2}{h_e^2}',r'\frac{2}{h_e^3}').replace(r'\Delta_',r'\ddot{\Delta}_',4))
 return r'{\small\[\begin{aligned}&'+s[2:-2].replace(r' + \frac{2}',r'\\ &\quad{}+ \frac{2}').replace(r'\\ =','=')+r'\end{aligned}\]}'
line(954,beam)
line(956,beam)
line(960,r'''\[\left.\begin{array}{llll}U_1=0,&U_2=0,&U_3=0.2146,&U_4=0\\
\dot U_1=0,&\dot U_2=0,&\dot U_3=0&\dot U_4=0\end{array}\right\}\quad\text{for }t=0\]''')
line(962,lambda s:s.replace('_{t+1}','_{s+1}').replace(')_t',')_s').replace(r'\tilde{U}',r'\dot{U}',1))
line(965,lambda s:s.replace(r'\frac{1}{3}',r'\frac{1}{2}'))
edit(344,('Euler-Bernoulli','Euler--Bernoulli'),('Q_1^5','Q_3^1'),(r'\tilde{U}',r'\ddot{U}'))
edit(341,(r'\begin{aligned}&',r'\begin{aligned}'+'\n&'))
edit(344,(r'\begin{aligned}&',r'\begin{aligned}'+'\n&'))
line(973,lambda s:s.replace(r'\frac{1}{2}',r'\frac{1}{3}'))
move(345,r'\bookfig{6.2.5}',r'clamped beam.}',345,'For two- and four-element')
move(346,r'\bookfig{6.2.6}',r'0.5$).}',345,'The problem can also')
edit(345,('K_i','K_s'),('Euler-Bernoulli','Euler--Bernoulli'))
edit(346,('$v =',r'$\nu ='),('K_1','K_s'),('Euler-Bernoulli','Euler--Bernoulli'))
page(346,lambda s:s.replace('%\n\n\n','%\n'))
block(994,1034,table('6.2.2',ls[993].split('} ',1)[1],'r'*9,r'''&\multicolumn{5}{c}{EBT elements}&\multicolumn{3}{c}{TBT elements$^*$}\\
\cmidrule(lr){2-6}\cmidrule(lr){7-9}
&\multicolumn{2}{c}{$\alpha=0.5,\gamma=1/3$}&\multicolumn{3}{c}{$\alpha=0.5,\gamma=0.5$}&\multicolumn{3}{c}{$\alpha=0.5,\gamma=0.5$}\\
\cmidrule(lr){2-3}\cmidrule(lr){4-6}\cmidrule(lr){7-9}
Time $t$&1&2&1&2&4&2L&4L&2Q''',re.sub(r'(-0\.\d{4})',r'$\1$',getrows(1001,1031)),r'\footnotesize\setlength{\tabcolsep}{4.3pt}',r'''
\par\smallskip
$^*$ 2L = two linear elements; 4L = four linear elements; 2Q = two quadratic elements.'''))
edit(347,('$El','$EI'))
for i in range(348,354):
 page(i,lambda s:re.sub(r'(?m)^(?:\\textbf\{)?Figure (P6\.\d+)\}? *$',r'\\bookfig{\1}{}',re.sub(r'(?m)^(?:\\textbf\{)?(6\.\d+(?:--5\.\d+)?)\}? ',r'\\problem{\1} ',s)))
def duo(i,k,l):
 a=r'\bookfig{P6.'+str(k)+'}{}'
 b=r'\bookfig{P6.'+str(l)+'}{}'
 assert a+'\n\n'+b in pages[i]
 edit(i,(a+'\n\n'+b,r'''\begin{figure}[htbp]\centering
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P6.%s}\figcap{P6.%s}{}\end{minipage}\hfill
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P6.%s}\figcap{P6.%s}{}\end{minipage}
\end{figure}'''%(k,k,l,l)))
duo(348,1,2)
duo(350,9,10)
for i in [349,353]:edit(i,('Euler-Bernoulli','Euler--Bernoulli')) if 'Euler-Bernoulli' in pages[i] else None
edit(350,('kG) < 1',r'kG) \ll 1'))
for n in [1109,1115]:line(n,lambda s:s.replace('aligned','gathered').replace('&=','='))
edit(351,('P_{cri}',r'P_{\text{cri}}'))
edit(352,(r'kg/m\textsuperscript{3}',r'kg/m\textsuperscript{2}'))
for i in [348,349,350]:
 page(i,lambda s:re.sub(r'\\bookfig\{(P6\.\d+)\}\{\}',r'\\begin{figure}[H]\\centering\\input{figures/fig-\1}\\figcap{\1}{}\\end{figure}',s.replace('[htbp]','[H]')))
edit(350,('disk ($I_1$)','disk ($J_1$)'))
edit(353,(r'\backsection{References',r'\clearpage\backsection{References'))
for i in list(pages):
 if i>353:del pages[i]
from finalize import finish
finish()
