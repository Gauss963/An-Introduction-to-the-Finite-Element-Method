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
line(166,r'''\begin{table}[htbp]\centering
\tabcap{5.2.1}{Types of commonly used support conditions for beams and frames.}
\small\renewcommand{\arraystretch}{1.15}
\newcommand{\supportcell}[2]{\begin{tabular}[t]{@{}l@{}}#1\\[4pt]\input{figures/table-5.2.1-#2}\end{tabular}}
\begin{tabular}{@{}lp{3.5cm}p{6.62cm}@{}}
\toprule
Type of support & Displacement boundary conditions & Force boundary conditions\\
\midrule
\supportcell{Free}{1}& None & All, as specified \\[6pt]
\supportcell{Pinned}{2}& $u=0$\newline $w=0$ & Moment is specified \\[6pt]
\supportcell{Roller (vertical)}{3} & $u=0$ & Transverse force and moment are specified \\[6pt]
\supportcell{Roller (horizontal)}{4} & $w=0$ & Horizontal force and bending moment are specified \\[6pt]
\supportcell{Fixed (or clamped)}{5} & $u=0$\newline $w=0$\newline $\dd w/\dd x=0$ & None specified \\[6pt]
\supportcell{Elastically restrained}{6} & \multicolumn{2}{l}{\begin{tabular}[t]{@{}l@{}}
$EI(\dd^2w/\dd x^2)+\mu\theta=M_0$, $M_0$ specified\\[2em]
$EI(\dd^3w/\dd x^3)+kw=Q_0$, $Q_0$ specified\end{tabular}}\\
\bottomrule
\end{tabular}
\end{table}''')
edit(257,('$Q^v$ and','$Q^v$, and'))
for n in [175,180,217]:line(n,vectors)
line(188,lambda s:r'{\setlength{\arraycolsep}{3.8pt}\renewcommand{\arraystretch}{1.6}'+vectors(s).replace('Q_3^1 + Q_4^1','Q_3^1 + Q_1^2')+'}')
edit(258,('Q_3^1 + Q_4^2','Q_3^1 + Q_1^2'))
page(258,vectors)
edit(256,('Displacement boundary conditions & Force boundary conditions',r'Displacement\newline boundary conditions & Force\newline boundary conditions'))
edit(258,(r'\[\begin{bmatrix} \frac{12EI}{L^3} + k',r'{\renewcommand{\arraystretch}{1.6}\[\begin{bmatrix} \frac{12EI}{L^3} + k'),(r'6 \\ L \end{Bmatrix}\]',r'6 \\ L \end{Bmatrix}\]}'))
edit(259,(r'\phi_j^e}{\dd x^2}\tag{5.2.28}',r'\phi_j^e(x)}{\dd x^2}\tag{5.2.28}'))
edit(260,('x_r','x_e'),('h_r','h_e'),(r'Q_3^1 + Q_4^1 \\ Q_5^2',r'Q_3^1 + Q_1^2 \\ Q_4^1 + Q_2^2 \\ Q_3^2'))
edit(261,(r'0 \\ 0 \\ U_1',r'0 \\ 0 \\ U_3'),(r'\left\{ \frac{Q_1^1}{Q_2^1} \right\}',r'\begin{Bmatrix} Q_1^1 \\ Q_2^1 \end{Bmatrix}'))
line(245,lambda s:s.replace('^{-1}',''))
edit(262,(r'\frac{15}{8}q_0L^3',r'\frac{15}{8}q_0L^2'),(r'\quad (5.2.29)'+'\n'+r' \end{aligned}',r'\end{aligned}\tag{5.2.29}'),(r'\dd ^3\phi_1^1',r'\dd ^3\phi_3^1'),(r'\frac{24}{L^3}',r'\frac{24}{L^2}'))
for i in [260,261,262]:page(i,vectors)
edit(263,('^r','^e'),(r'\frac{17}{60}',r'\frac{17}{80}'))
line(271,r'''\[\begin{gathered}
q_0=24\ \text{kN/m},\quad F_0=60\ \text{kN},\quad L=3\ \text{m},\quad M_0=0\ \text{kN-m}\\
E=200\times 10^6\ \text{kN/m}^2,\quad I=29\times 10^6\ \text{mm}^4,\quad(EI=5800\ \text{kN-m}^2)
\end{gathered}\tag{5.2.33}\]''')
def rows(a,b):
 return [l.strip().removesuffix(r'\\').rstrip() for l in raw.splitlines()[a-1:b] if l.strip()]
def tabnum(a,b):
 return '\n'.join('$'+'$ & $'.join(l.split(' & '))+'$' for l in rows(a,b))
block(275,317,table('5.2.2',raw.splitlines()[274].split('} ',1)[1],'ccccccc',r'''&\multicolumn{2}{c}{$w$ (m)}&\multicolumn{2}{c}{$-\theta=\dd w/\dd x$}&\multicolumn{2}{c}{$-M\times 10^{-6}$ (kN m)}\\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(lr){6-7}
$x$ (m) & FEM & Exact & FEM & Exact & FEM & Exact''',tabnum(280,312).replace(r'\textsuperscript{1}',r'^{\dagger}').replace('*','^*'),r'\small\setlength{\tabcolsep}{9pt}',r'''\par\smallskip
\begin{minipage}{.86\linewidth}\footnotesize
$^*$ 0.0932 from the second element.\\
$^\dagger$ Nodal values; all others are computed by interpolation;
\end{minipage}'''))
line(325,lambda s:s.replace(r'\dd ^2w/\dd x^2',r'\dd ^3w/\dd x^3',1))
edit(264,('[htbp]','[H]'),('.86\\linewidth','.79\\linewidth'))
edit(262,(r'\[\begin{aligned}'+'\n'+r' \left\{',r'{\renewcommand{\arraystretch}{1.3}\[\begin{aligned}'+'\n'+r' \left\{'),(r'\tag{5.2.29}\]',r'\tag{5.2.29}\]}'))
block(332,333,r'''{\small\setlength{\arraycolsep}{3.5pt}
\[10^7\begin{bmatrix}
0.2400 & -1.2000 & -0.2400 & -1.2000 &&&& \\
       &  8.0000 & 1.2000 & 4.0000 &&&\mathbf 0&\\
       &         & 0.3094 & 0.7833 & -0.0694 & -0.4167 &&\\
       &         &        & 11.3333 & 0.4167 & 1.6667 && \\
       &         &        &         & 0.6250 & -1.2500 & -0.5556 & -1.6667\\
       &         &        &         &        & 10.0000 & 1.6667 & 3.3333\\
       & \rlap{\text{symmetric}} &&&&&0.5556 & 1.6667\\
       &&&&&&&6.6667
\end{bmatrix}\]\nopagebreak}''')
line(336,r'''\[\times\begin{Bmatrix}U_1\\U_2\\U_3\\U_4\\U_5\\U_6\\U_7\\U_8\end{Bmatrix}
=10^3\begin{Bmatrix}12\\-20\\12\\20\\0\\0\\0\\0\end{Bmatrix}
+\begin{Bmatrix}Q_1^1\\Q_2^1\\Q_3^1+Q_1^2\\Q_4^1+Q_2^2\\Q_3^2+Q_1^3\\Q_4^2+Q_2^3\\Q_3^3\\Q_4^3\end{Bmatrix}\]''')
line(338,r'''\[Q_2^1=0,\quad Q_3^1+Q_1^2=0,\quad Q_4^1+Q_2^2=0,\quad Q_3^2+Q_1^3=F_0,\quad Q_4^2+Q_2^3=-aF_0\]''')
line(339,lambda s:s.replace('Q_1^2','Q_3^3').replace('Q_4^1','Q_4^3'))
line(342,r'''{\small\setlength{\arraycolsep}{3.4pt}\[10^7\begin{bmatrix}
0.24+\alpha &-1.200&-0.240&-1.200&0.000&0.000\\
&8.000&1.200&4.000&0.000&0.000\\
&&0.309&0.783&-0.069&-0.417\\
&&&11.333&0.417&1.667\\
&&\rlap{\text{symmetric}}&&0.625&-1.250\\
&&&&&10.000
\end{bmatrix}
\begin{Bmatrix}U_1\\U_2\\U_3\\U_4\\U_5\\U_6\end{Bmatrix}
=10^3\begin{Bmatrix}12\\-20\\12\\20\\10\\-10\end{Bmatrix}\]}''')
line(344,r'''\[\begin{Bmatrix}Q_3^3\\Q_4^3\end{Bmatrix}
 =10^7\begin{bmatrix}-0.5556&1.6667\\-1.6667&3.3333\end{bmatrix}
 \begin{Bmatrix}U_5\\U_6\end{Bmatrix}\]''')
edit(266,('10^{-7}$ k','10^{-7}k$'),('U_5 = -0.003686','U_2 = -0.003686'),(r'(Q_1^3)_{\text{equil}}',r'(Q_3^3)_{\text{equil}}'))
edit(267,('Q_3^1','Q_3^3'),('Q_4^1','Q_4^3'),('0,16104','0.16104'),('Euler-Bernoulli','Euler--Bernoulli'))
line(367,lambda s:re.sub(r'\[(q\^\d|0)\]',r'\\{\1\\}',vectors(s)))
edit(266,(r'; \quad',r';\;'),(r', \quad U_',r',\; U_'))
line(376,r'\[Q_3^1+Q_1^2=0,\quad Q_4^1+Q_2^2=0,\quad Q_4^2+Q_2^3=0,\quad Q_3^3=500,\quad Q_4^3=0\]')
edit(268,('Q_3^2 + Q_4^1','Q_3^2 + Q_1^3'))
line(383,lambda s:s.replace('cases','dcases').replace('16,384','16{,}384').replace('6,554,368','6{,}554{,}368').replace('506,066','506{,}066').replace('12,000','12{,}000'))
def grouped():
 out=[]
 for j,row in enumerate(rows(391,425)):
  data=[v.strip() for v in row.split('&')]
  if j%3==0:
   x=data[0];data[0]=''
  else:data.insert(0,x if j%3==1 else '')
  assert len(data)==8
  out.append(('\\addlinespace[4pt]\n' if j and j%3==0 else '')+' & '.join('$'+n+'$' if n else '' for n in data))
 return '\n'.join(out)
block(386,428,table('5.2.3',raw.splitlines()[385].split('} ',1)[1],'ccrrrrrr',r'''&&\multicolumn{2}{c}{$w_0\times10^6$}&\multicolumn{2}{c}{$(-\dd w_0/\dd x)\times10^6$}&\multicolumn{2}{c}{$-(\dd^2w_0/\dd x^2)\times10^6$}\\
\cmidrule(lr){3-4}\cmidrule(lr){5-6}\cmidrule(lr){7-8}
$x$&$N^\dagger$&FEM&Exact&FEM&Exact&FEM&Exact''',grouped(),r'\small\setlength{\tabcolsep}{5.3pt}',r'''\par\smallskip
\begin{minipage}{.95\linewidth}\footnotesize
$^\dagger$ '''+raw.splitlines()[427].split('}',1)[1]+'\n'+r'\end{minipage}',placement='H'))
edit(269,(r'\addlinespace[4pt] \\',r'\addlinespace[5pt]'))
line(436,lambda s:vectors(s).replace(r'\vdots & \vdots & \vdots & \vdots & \vdots',r'\cdots & \cdots & \cdots & \vdots & \cdots').replace(r'\\ \vdots \\',r'\\ \cdots \\'))
page(270,vectors)
edit(271,(r'\begin{bmatrix} h & 2EI \\ 4EI & h^3 \end{bmatrix}',r'\frac{h}{4EI}\,\frac{2EI}{h^3}'))
line(450,lambda s:r'{\small\setlength{\arraycolsep}{3pt}\renewcommand{\arraystretch}{1.72}'+s.replace(r'\\ -\frac{3}{a^3} & \frac{3}{a}',r'\\ -\frac{3}{a^2} & \frac{3}{a}').replace(r'\frac{5}{b}',r'\frac{2}{b}').replace(r'\frac{12}{b^2}',r'\frac{12}{b^3}').replace(r'Q_4^1 + Q_2^2 \end',r'Q_4^1 + Q_2^2 \\ Q_3^2 \\ Q_4^2 \end')+'}')
line(454,lambda s:r'{\renewcommand{\arraystretch}{1.72}'+s.replace('w_1^1 = w_1^2','w_2^1 = w_1^2')+'}')
page(271,vectors)
edit(272,('b^4}{2 E I','b^3}{2 E I'))
move(272,r'\bookfig{5.3.1}',r'normal after deformation.}',273,'The equilibrium equations')
page(272,lambda s:s.rstrip()+'\n')
edit(274,('Euler-Bernoulli','Euler--Bernoulli'),('x_{e+1}','x_{e-1}'))
line(530,'')
line(532,lambda s:s+'\n'+r'\end{enumerate}')
line(535,lambda s:s.replace(r'\right]_{x=x_a+h_e/2} \Big|_{x=x_a+h_e/2}',r'\Big|_{x=x_a+h_e/2}\right]'))
edit(253,(r'\[[K^e] =',r'\[\begin{gathered}[K^e] ='.replace('{gathered}[','{gathered}{}[')),(r'\]}'+'\n'+r'\[\{F^e\}',r'\\[5pt]\{F^e\}'),(r'\tag{5.2.18}\]',r'\end{gathered}\tag{5.2.18}\]}'))
edit(262,(r'\arraystretch}{1.3}',r'\arraystretch}{1.46}'))
edit(277,('c_j','c_f'))
line(548,r'\[\begin{bmatrix} [K^{11}] & [K^{12}] \\ {[K^{21}]} & [K^{22}] \end{bmatrix} \begin{Bmatrix}\{w\}\\\{s\}\end{Bmatrix} = \begin{Bmatrix}\{F^1\}\\\{F^2\}\end{Bmatrix}\tag{5.3.16}\]')
def slim(s):return r'{\small\setlength{\arraycolsep}{3.8pt}'+vectors(s)+'}'
line(560,lambda s:slim(s.replace(r'Q_3^e \\ 0 \\ Q_2^e',r'Q_3^e \\ Q_2^e')))
edit(278,('x_2}^{x_5','x_a}^{x_b'))
move(278,r'\bookfig{5.3.3}',r'Generalized forces.}',278,'Note that node')
page(278,lambda s:s.rstrip()+'\n')
edit(279,('w_c^e + w_2^e','w_1^e + w_2^e'),('q_f^e','q_i^e'))
line(585,lambda s:s.replace('c_f','c_i'))
line(575,lambda s:r'{\renewcommand{\arraystretch}{1.42}'+vectors(s).replace('aligned','gathered')+'}')
def alignblock(s):
 return r'\[\begin{aligned}'+s[2:].replace(' = ',' &= ').replace('\\]\n\\[',r'\\'+'\n').replace(r'\tag',r'\end{aligned}\tag')
block(592,595,alignblock)
block(596,599,alignblock)
line(612,lambda s:vectors(s.replace(r'\begin{pmatrix} 2E_e I_e \\ \mu_e h_e^3 \end{pmatrix}',r'\left(\frac{2E_e I_e}{\mu_e h_e^3}\right)')))
line(616,vectors)
edit(282,('A_e K_e','A_e K_s'),('x_0}^{x_0','x_a}^{x_b'))
line(629,slim)
line(631,slim)
def subtab(start,last,num,headers,body,foot,cols=7):
 out=[]
 for x in rows(*body):
  out.append(x if '&' in x else r'\multicolumn{'+str(cols)+'}{'+('c' if num==1 else 'l')+'}{'+x+'}')
 block(start,last,table('5.3.'+str(num),rows(start,start)[0].split('} ',1)[1],'l'+'r'*(cols-1),headers,'\n'.join(out),r'\small\setlength{\tabcolsep}{5.7pt}',r'\par\smallskip\footnotesize '+foot,placement='H'))
subtab(649,687,1,r'''Element & $N^*=1$ & $N=2$ & $N=4$ & $N=1$ & $N=2$ & $N=4$ \\
\cmidrule(lr){2-4}\cmidrule(lr){5-7}
&\multicolumn{3}{c}{$w(L/2)\times (EH^3/q_0L^4)$}&\multicolumn{3}{c}{$-\Psi(0)\times10^3$}''',(654,682),r'$^*N$ is the number of elements used in the half beam.\\ $^1$ Exact values compared to the respective beam theories.')
edit(283,('w^J','w^T'),(r'\topic{Uniform Load}',r'\par\smallskip\noindent\emph{Uniform Load}'),(r'\topic{Sinusoidal Load}',r'\par\smallskip\noindent\emph{Sinusoidal Load}'))
line(700,lambda s:s.replace('] = ',r'] \\ & = '))
subtab(727,749,2,r'''&\multicolumn{4}{c}{$w(L)$ (m)}&\multicolumn{4}{c}{$-\Psi(L)$}\\
\cmidrule(lr){2-5}\cmidrule(lr){6-9}
$N$&EBE& RIE& CIE-1& IIE& EBE& RIE& CIE-1& IIE''',(732,746),r'$^1$ For EBE, $\Psi=\theta\equiv-\dd w/\dd x$.',9)
edit(284,('M^T(0)','M^E(0)'))
subtab(752,770,3,r'''&\multicolumn{3}{c}{Linear}&\multicolumn{3}{c}{Quadratic}\\
\cmidrule(lr){2-4}\cmidrule(lr){5-7}
Element & $N=2$ & $N=4$ & $N=8$ & $N=1$ & $N=2$ & $N=4$''',(757,767),r'$^1$ Gauss integration rule used to evaluate bending and shear terms.')
edit(285,(r'10^3 = 0.1355',r'10^2 = 0.1355'),(r'\begin{enumerate}',r'\begin{enumerate}[start=3]'))
line(795,lambda s:slim(s.replace('bar{s}','bar{S}').replace(r'\end{bmatrix} \begin',r'\end{bmatrix}^e \begin',1)))
line(797,lambda s:vectors(s.replace(r'\bar{F}_1 \\ \bar{q}',r'\bar{f}_1 \\ \bar{q}').replace(r'\bar{F}_2 \\ \bar{q}',r'\bar{f}_2 \\ \bar{q}')))
line(798,lambda s:r'{\small'+s.replace(r'\quad',r'\;')+'}')
edit(287,('GAK_z','GAK_s'))
move(287,r'\bookfig{5.4.2}',r'in the global coordinates.}',287,'The local coordinates')
page(287,lambda s:s.rstrip()+'\n')
line(813,vectors)
line(815,r'''\[\begin{Bmatrix}\bar u_1\\ \bar w_1\\ \bar S_1\\ \bar u_2\\ \bar w_2\\ \bar S_2\end{Bmatrix}^{e}=
\begin{bmatrix}
\cos\alpha&\sin\alpha&0&&&\\
-\sin\alpha&\cos\alpha&0&&\mathbf{0}&\\
0&0&1&&&\\
&&&\cos\alpha&\sin\alpha&0\\
&\mathbf{0}&&-\sin\alpha&\cos\alpha&0\\
&&&0&0&1
\end{bmatrix}^e\begin{Bmatrix}u_1\\w_1\\S_1\\u_2\\w_2\\S_2\end{Bmatrix}^e\tag{5.4.6a}\]
or
\[\{\bar{\Delta}^e\}=[T^e]\{\Delta^e\}\tag{5.4.6b}\]
Analogously, the element force vectors in the local and global coordinate systems are related according to
\[\{\bar F\}^e=[T]^e\{F\}^e\tag{5.4.7}\]
Returning to Eq.~(5.4.1a), we substitute the transformation equations (5.4.6b) and (5.4.7) into (5.4.1a) and obtain
\[[\bar K]^e[T]^e\{\Delta\}^e=[T]^e\{F\}^e\]
Premultiplying both sides with $[T]^{-1}=[T]^{\mathrm T}$, we obtain
\[[T]^{\mathrm T}[\bar K]^e[T]^e\{\Delta\}^e=\{F\}^e\quad\text{or}\quad[K]^e\{\Delta\}^e=\{F\}^e\tag{5.4.8}\]
where
\[[K^e]=[T]^{\mathrm T}[\bar K]^e[T]^e,\quad \{F\}^e=[T]^{\mathrm T}\{\bar F\}^e\tag{5.4.9}\]
Thus, if we know the element matrices $[\bar K]^e$ and $\{\bar F\}^e$ of an element $\Omega_e$ in the local coordinate system $(\bar x,\bar y,\bar z)$, the element matrices in the global coordinate system are obtained by (5.4.9).

Using $[\bar K]^e$ and $\{\bar F\}^e$ from Eq.~(5.4.1b) in (5.4.9) and carrying out the indicated matrix multiplications, we arrive at the following element stiffness matrix $[K^e]$ referred to the''')
def splitK(s):
 a=s.split(r'\begin{bmatrix}')[1].split(r'\end{bmatrix}')[0].strip().split(r' \\ ')
 assert len(a)==12
 return r'''{\small\renewcommand{\arraystretch}{1.28}
\[\begin{aligned}
[K]^e &=\frac{2EI}{\mu_0h^3}\left[\begin{matrix}
'''+(' \\\\\n'.join(a[:6]))+r'''
\end{matrix}\right.\\[5pt]
&\qquad\left.\begin{matrix}
'''+(' \\\\\n'.join(a[6:]))+r'''
\end{matrix}\right]
\end{aligned}\tag{5.4.10a}\]}'''
line(819,splitK)
line(820,lambda s:vectors(s).replace(r'\end{Bmatrix}',r'\end{Bmatrix}^e'))
line(833,slim)
line(839,slim)
edit(291,('Q_3^1 + Q_2^2','Q_5^1 + Q_2^2'),('^c','^e'),('[u^e]',r'\{u^e\}'))
line(850,vectors)
line(852,lambda s:r'{\small'+s.replace(r'\quad',r'\;')+'}')
line(858,vectors)
def frame(a,b,k):
 rs=rows(a,b)
 n=9 if k==1 else 7
 body=rs[3:-3]
 if k==1:body[1]=body[1].replace('bar{v}','bar{w}');body[2]=body[2].replace('-0.0016','$-0.0016$')
 else:body=[('& ' if j%2 else '')+v for j,v in enumerate(body)]
 foot=r'\par\smallskip\begin{minipage}{.96\linewidth}\footnotesize '+rs[-2]+r'\\'+rs[-1]+r'\end{minipage}'
 block(a,b,table('5.4.'+str(k),rs[0].split('} ',1)[1],'c'+'r'*(n-1),rs[2],'\n'.join(body),r'\small\setlength{\tabcolsep}{4pt}' if k==1 else r'\small',foot,placement='H').replace(r'\textsuperscript{†}',r'$^\dagger$'))
frame(862,874,1)
frame(876,914,2)
for i in range(293,302):
 page(i,lambda s:re.sub(r'(?m)^(?:\\textbf\{)?Figure (P5\.\d+)\}? *$',r'\\bookfig{\1}{}',re.sub(r'(?m)^(?:\\textbf\{)?(5\.\d+(?:--5\.\d+)?)\}? ',r'\\problem{\1} ',s)))
def duo(i,k,l):
 a=r'\bookfig{P5.'+str(k)+'}{}'
 b=r'\bookfig{P5.'+str(l)+'}{}'
 assert a+'\n\n'+b in pages[i]
 edit(i,(a+'\n\n'+b,r'''\begin{figure}[htbp]\centering
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P5.%s}\figcap{P5.%s}{}\end{minipage}\hfill
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P5.%s}\figcap{P5.%s}{}\end{minipage}
\end{figure}'''%(k,k,l,l)))
edit(293,('M_{bb}',r'M_{\theta\theta}'))
edit(294,(' v '+r'\frac',r' \nu \frac'),('1-v^2',r'1-\nu^2'),(r'\quad (1)',r'\tag{1}'),(r'\quad (2)',r'\tag{2}'),(r'\begin{enumerate}',r'\begin{enumerate}[label=(\alph*)]'))
line(976,'')
page(295,lambda s:s.replace('\n\n\n','\n\n'))
for n in range(6,14,2):duo(295,n,n+1)
for i in [295]:page(i,lambda s:s.replace('[htbp]','[H]'))
duo(296,16,17)
duo(296,18,19)
for i in [296]:page(i,lambda s:re.sub(r'\\bookfig\{(P5\.\d+)\}\{\}',r'\\begin{figure}[H]\\centering\\input{figures/fig-\1}\\figcap{\1}{}\\end{figure}',s.replace('[htbp]','[H]')))
block(998,1000,r'\begin{center}\input{figures/fig-P5.signs}\end{center}')
duo(297,20,24)
def stay(i):
 page(i,lambda s:re.sub(r'\\bookfig\{(P5\.\d+)\}\{\}',r'\\begin{figure}[H]\\centering\\input{figures/fig-\1}\\figcap{\1}{}\\end{figure}',s.replace('[htbp]','[H]')))
for i in [297,298]:stay(i)
for i in [299,300]:stay(i)
edit(301,(r'\backsection{References',r'\clearpage\backsection{References'))
for i in list(pages):
 if i>301:del pages[i]
from finalize import finish
finish()
