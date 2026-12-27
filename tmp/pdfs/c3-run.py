from base import *
block(41,89,lambda s:r'''\begin{table}[htbp]
\tabcap{3.1.1}{Steps involved in the finite element analysis of a typical problem.}
\small\hrule\smallskip
\setlist[enumerate]{leftmargin=*,topsep=2pt,itemsep=1pt}
'''+re.sub(r'\\item \([abc]\) ',r'\\item ','\n'.join(l for n,l in enumerate(s.splitlines(),41) if n not in (41,57,58,62)).replace('^c','^e').replace(r'\item Assembly',r'\end{enumerate}'+'\n'+r'\item Assembly').replace('      \\begin{enumerate}',r'\begin{enumerate}[label=(\alph*)]'))+r'''
\smallskip\hrule
\end{table}''')
block(107,129,lambda s:r'''\begin{table}[htbp]
\centering\tabcap{3.2.1}{'''+s.splitlines()[0].split('} ',1)[1]+r'''}
\footnotesize\setlength{\tabcolsep}{3pt}
\renewcommand{\arraystretch}{1.1}
\begin{tabularx}{\linewidth}{@{}*{6}{>{\raggedright\arraybackslash}X}@{}}
\toprule
Field of study & Primary variable & \multicolumn{3}{c}{Problem data} & Secondary variable\\
\cmidrule(lr){3-5}
& $u$ & $a$ & $c$ & $f$ & $Q$ \\
\midrule
'''+ '\n\\addlinespace\n'.join(l.replace('Shear $GJ$',r'Shear stiffness $GJ$') for l in s.splitlines()[5:] if ' & ' in l)+r'''
\bottomrule
\end{tabularx}
\par\smallskip\raggedright
'''+s.splitlines()[-1].replace(r'\dd ^4','d^4')+'\n'+r'\end{table}')
# Float insertions must not interrupt a paragraph.
move(118,r'\bookfig{3.2.1}','(a) or (b).}',118,r'\subsection{Discretization')
move(119,r'\begin{table}',r'\end{table}',119,r'\bookfig{3.2.2}')
move(119,r'\begin{table}',r'\end{table}',120,'The number of elements')
move(119,r'\bookfig{3.2.2}','(mesh).}',120,'The number of elements')
for i in (118,119):page(i,lambda s:s.strip()+'\n')
edit(123,('I^e(w)','l^e(w)'))
edit(124,('- I^e(u)','- l^e(u)'),('- I^e(w)','- l^e(w)'),('x_0','x_a'))
line(232,vectors)
edit(120,('[c^e]',r'\{c^e\}'))
edit(124,('$I^e(u)$ represents the work','$l^e(u)$ represents the work'))
line(281,vectors)
line(325,r'''\[\begin{aligned}
0&=\sum_{i=1}^{n-1}\left\{\int_{x_i^e}^{x_{i+1}^e}\left(a\frac{\dd w}{\dd x}\frac{\dd u}{\dd x}+cwu-wf\right)\dd x
 -\left[w(x)a\frac{\dd u}{\dd x}\right]_{x_i^e}^{x_{i+1}^e}\right\}\\
 &=\int_{x_1^e}^{x_n^e}\left(a\frac{\dd w}{\dd x}\frac{\dd u}{\dd x}+cwu-wf\right)\dd x
 - w(x_1^e)\left(-a\frac{\dd u}{\dd x}\right)_{x_1^e}-w(x_2^e)\left(a\frac{\dd u}{\dd x}\right)_{x_2^e}\\
 &\quad-w(x_2^e)\left(-a\frac{\dd u}{\dd x}\right)_{x_2^e}-w(x_3^e)\left(a\frac{\dd u}{\dd x}\right)_{x_3^e}-\dots\\
 &\quad-w(x_{n-1}^e)\left(-a\frac{\dd u}{\dd x}\right)_{x_{n-1}^e}-w(x_n^e)\left(a\frac{\dd u}{\dd x}\right)_{x_n^e}\\
 &=\int_{x_1^e}^{x_n^e}\left(a\frac{\dd w}{\dd x}\frac{\dd u}{\dd x}+cwu-wf\right)\dd x
 -w(x_1^e)\left(-a\frac{\dd u}{\dd x}\right)_{x_1^e}\\
 &\quad-w(x_2^e)\left[\left(a\frac{\dd u}{\dd x}\right)_{x_2^{e-}}+
 \left(-a\frac{\dd u}{\dd x}\right)_{x_2^{e+}}\right]\\
 &\quad-w(x_3^e)\left[\left(a\frac{\dd u}{\dd x}\right)_{x_3^{e-}}+
 \left(-a\frac{\dd u}{\dd x}\right)_{x_3^{e+}}\right]\\
 &\quad\cdots-w(x_{n-1}^e)\left[\left(a\frac{\dd u}{\dd x}\right)_{x_{n-1}^{e-}}+
 \left(-a\frac{\dd u}{\dd x}\right)_{x_{n-1}^{e+}}\right]-w(x_n^e)\left(a\frac{\dd u}{\dd x}\right)_{x_n^e}\\
 &=\int_{x_1^e}^{x_n^e}\left(a\frac{\dd w}{\dd x}\frac{\dd u}{\dd x}+cwu-wf\right)\dd x
 -w(x_1^e)Q_1^e-w(x_2^e)Q_2^e-w(x_3^e)Q_3^e\\
 &\quad-\dots-w(x_{n-1}^e)Q_{n-1}^e-w(x_n^e)Q_n^e
\end{aligned}\tag{3.2.29a}\]''')
edit(132,('x_i^{e^-}$ and $x_j^{e^+}', 'x_i^{e-}$ and $x_i^{e+}'))
block(329,331,r'''\[\begin{gathered}
Q_1^e=\left(-a\frac{\dd u}{\dd x}\right)_{x_1^e},\quad
Q_2^e=\left[\left(a\frac{\dd u}{\dd x}\right)_{x_2^{e-}}+
 \left(-a\frac{\dd u}{\dd x}\right)_{x_2^{e+}}\right]\\
\vdots\\
Q_{n-1}^e=\left[\left(a\frac{\dd u}{\dd x}\right)_{x_{n-1}^{e-}}+
 \left(-a\frac{\dd u}{\dd x}\right)_{x_{n-1}^{e+}}\right],\quad
Q_n^e=\left(a\frac{\dd u}{\dd x}\right)_{x_n^e}
\end{gathered}\tag{3.2.29b}\]''')
for n in (337,338,340,342):
 line(n,lambda s:r'{\small '+(s.replace(r'\psi_1',r'\psi_i') if n==340 else s).replace(r'\[0',r'\[\begin{gathered}0').replace(r'\quad (',r'\\ (').replace(r'\]',r'\end{gathered}\]}'))
edit(133,('[u^e]',r'\{u^e\}'))
line(376,vectors)
page(119,lambda s:re.sub(r'%\n+materially','%\nmaterially',s))
edit(134,(r'where $\bar{x} = x_1',r'where $x = x_1'))
line(400,lambda s:s.replace('h_{ir}','h_e'))
line(412,vectors)
line(414,lambda s:s.replace('x_0','x_a').replace('x_{nb}','x_b'))
line(420,lambda s:vectors(s.replace(r'\begin{pmatrix} a_e \\ h_e \end{pmatrix}',r'\left(\frac{a_e}{h_e}').replace(r'= \begin{pmatrix}',r'\right)\begin{pmatrix}').replace('pmatrix','Bmatrix')))
line(422,lambda s:vectors(s.replace(r'\[\begin{pmatrix}',r'\[\begin{gathered}\left(').replace(r'\end{pmatrix}',r'\right)',1).replace('pmatrix','Bmatrix').replace(r'\tag',r'\end{gathered}\tag')))
block(435,449,lambda s:s.split('\n(a)')[0].replace('\\end{enumerate}\n','').replace('\n\\begin{enumerate}\n','\n').replace('_{l_1}','_1').replace('Q_l','Q_I').replace('$l$','$I$').replace(r'\\ Q_I & \text{is applied}',r'\\ & Q_I\text{ is applied}')+'\n\\end{enumerate}')
edit(139,('$u_k','$u_h'),(r'element $\Omega_e$. For',r'element $\Omega_g$. For'))
edit(140,(' + Q_1 \\end',' + Q_I \\end'))
for a,b in [(480,486),(488,497),(499,502)]:
 def format(s):
  s=s.replace("K_{nn}^e U_{N+n-2}", "K_{n(n-1)}^e U_{N+n-2}").replace("vdots \\tag{3.2.49}", "vdots \\\\")
  s=re.sub(r' (\\tag\{[^{}]*\})', '',s)
  s=s.replace(' \\end{aligned}\\]\n\\[\\begin{aligned}\n','').replace(r'\end{aligned}\]',r'\end{aligned}\tag{3.2.'+str({480:48,488:49,499:50}[a])+r'}\]')
  return r'{\small\setlength{\arraycolsep}{4pt}'+vectors(s).replace(r'& \vdots & \vdots & \vdots',r'\hdotsfor{5}').replace(r'\\ 0 & & &',r'\\ & \mathbf{0} & &').replace('& 0 ',r'& \mathbf{0} ')+'}'
 block(a,b,format)
for n in (518,553,567,579):
 line(n,lambda s:r'{\small\setlength{\arraycolsep}{3.5pt}'+vectors(s).replace(r'f_1^1 \\ f_2^1',r'f_1^1 \\ f_1^2')+'}')
def expl(s):
 return s.replace(r'\begin{enumerate}',r'\par\medskip\noindent\begin{tabularx}{\linewidth}{rX}').replace(r'\end{enumerate}',r'\end{tabularx}\par\medskip\noindent').replace(r'\item ','').replace(' because ',' & because ').replace('\n\n',' \\\\\n')
block(524,528,expl)
block(533,535,lambda s:expl(s).split(r'\end{tabularx}')[0]+'\\\\')
block(538,539,r'''$K_{24}=0$ & because global nodes 2 and 4 do not belong to the same element\\
$K_{33}=K_{22}^1 + K_{22}^2 + K_{11}^3$ &
\end{tabularx}\par\medskip\noindent''')
edit(146,(r'u_h^\epsilon','u_h^e'))
move(147,r'\bookfig{3.2.11}','solution.}',147,'The secondary variables')
page(147,lambda s:s.rstrip()+'\n')
edit(148,('^c','^e'),('x_0','x_a'),('x_c','x_b'),('a_c','a_e'),('c_c','c_e'),('h_c','h_e'))
for n in (657,658,660,681,682,686):
 line(n,lambda s:vectors(s.replace('pmatrix','Bmatrix')))
edit(149,('Q_3^2','Q_2^2'),('Q_3^3','Q_2^3'),('Q_4^1','Q_2^4'))
edit(150,('du_1','du_h'),('du_4','du_h'),('K^*','K^e'),('Q_4^1','Q_1^2'),('Q_5^2','Q_2^2'))
edit(151,('and $U_3 = 0','and $U_5 = 0'))
for i in (150,153):
 edit(i,('_{def}',r'_{\mathrm{def}}'),('_{equil}',r'_{\mathrm{equil}}'))
line(690,lambda s:s.replace(r'\mathcal{O}', 'Q').replace('du_1','du_h').replace('du_f',r'\mathrm{def}').replace(' = - ',r'\\ &= - '))
block(691,735,lambda s:r'''\begin{table}[htbp]
\centering\renewcommand{\thetable}{3.2.1}\caption{'''+s.split('} ',1)[1].splitlines()[0]+r'''}\label{tab:3.2.1-results}
\small\renewcommand{\arraystretch}{1.19}
\begin{tabular*}{.94\linewidth}{@{\extracolsep{\fill}}cccccc@{}}
\toprule
&\multicolumn{3}{c}{FEM$^*$ solution}&Ritz$^\dagger$&Exact\\
\cmidrule(lr){2-4}
$x$ & 4L & 2Q & 4Q & Solution & Solution\\
\midrule
'''+ '\n'.join(l for l in s.splitlines() if re.match(r'[01]\.',l)).replace(r'\textbf{0.0000}',r'\textbf{0.0000}$^\ddagger$',1)+r'''
\bottomrule
\end{tabular*}
\par\smallskip\begin{minipage}{.94\linewidth}\footnotesize
$^*$ FEM, finite element method\\
$^\dagger$ Three-parameter Ritz solution from Example~2.5.1.\\
$^\ddagger$ Numbers in bold are the nodal values; others are the interpolated values
(4L = 4 linear elements; 2Q = 2 quadratic elements; 4Q = 4 quadratic elements).
\end{minipage}
\end{table}''')
edit(147,('$Q_2^1$', '$Q_1^2$'))
edit(153,(r'= \left[ \frac{U_1}',r'\\ &= \left[ \frac{U_3}'),(r'\frac{U_2}',r'\frac{U_4}'),(r'\frac{U_3}{h} \left( -1',r'\frac{U_5}{h} \left( -1'))
for i in [155,156]:page(i,vectors)
block(837,839,lambda s:re.sub('(?<![a-zA-Z])l(?![a-zA-Z])','I',s))
edit(158,('$Q_8$','$Q$s'),('cases','Bmatrix'),(r'\Phi_j',r'\Phi_J'),('U_j','U_J'),('j=1','J=1'))
page(158,lambda s:re.sub(r'\\\[.*?\\\]',lambda m:r'{\small '+m[0]+'}' if len(m[0])>175 else m[0],s))
for i in (154,157):page(i,lambda s:'\n'+s)
move(159,r'\bookfig{3.4.1}','problem.}',159,'Consider the differential')
page(159,lambda s:re.sub(r'%\n+the radial','%\nthe radial',s))
edit(160,('[u^e]',r'\{u^e\}'),('a = a_e$','a = a_e r$'),(r'\left\{ \frac{3r_a + h_e}{3r_a + 2h_e} \right\}',r'\begin{Bmatrix}3r_a+h_e\\3r_a+2h_e\end{Bmatrix}'),(r'\left\{ \frac{r_a}{4r_a + 2h_e} \right\}',r'\begin{Bmatrix}r_a\\4r_a+2h_e\\r_a+h_e\end{Bmatrix}'))
line(903,lambda s:s.replace(r'\[',r'\[\begin{gathered}').replace(r', \beta',r',\\ \beta').replace(r'\tag',r'\end{gathered}\tag'))
for n in (907,909,911,913):
 line(n,lambda s:re.sub(r'\[(f\^\d)\]',r'\\{\1\\}',vectors(s)).replace('[K^4]', '[K^2]'))
line(915,lambda s:r'{\small\setlength{\arraycolsep}{2.8pt}'+vectors(s).replace('Q_2^1 + Q_3^1','Q_2^1 + Q_1^2').replace('Q_2^2 + Q_3^1','Q_2^2 + Q_1^3').replace('Q_2^3 + Q_3^1','Q_2^3 + Q_1^4')+'}')
line(919,lambda s:r'{\small '+s.replace('Q_3^1','Q_2^3').replace('Q_3^2','Q_2^4').replace('U_3','U_5').replace(r'\quad',r'\;')+'}')
line(921,lambda s:r'{\small\setlength{\arraycolsep}{3pt}'+vectors(s)+'}')
for i in range(163,167):
 page(i,lambda s:re.sub(r'\\quad \((\d[a-z]?)\)(?=\\\])',r'\\tag{\1}',re.sub(r'^(3\.\d+) ',r'\\problem{\1} ',s,flags=re.M)).replace(r'\epsilon','e').replace('_{def}',r'_{\mathrm{def}}').replace('Answer:',r'\noindent\emph{Answer:}'))
edit(163,('(a) Develop',r'\begin{enumerate}[label=(\alph*)]\item Develop'),('(b) Assume',r'\item Assume'),(r'\problem{3.1}',r'\end{enumerate}'+'\n'+r'\problem{3.1}'),(r'$\psi_j^e$ for the weight',r'$\psi_i^e$ for the weight'))
edit(164,(r'w_1 = \psi_1',r'w_1 = \psi_i'),(r'w_2 = \varphi_1',r'w_2 = \varphi_i'),('(E and A','($E$ and $A$'))
edit(165,('Figure P3.9',r'\bookfig{P3.9}{}'),('U_3 = 1.4821','U_5 = 1.4821'))
for i in list(pages):
 if i>166:del pages[i]
from finalize import finish
finish()
