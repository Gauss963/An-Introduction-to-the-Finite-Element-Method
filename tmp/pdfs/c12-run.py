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
def longmath(s,*tokens):
 s=s.replace(r'\[0 =',r'\[\begin{aligned}0 &=')
 for tok in tokens:
  s=s.replace(tok,(r'\right. \\ &\quad\left.{}' if tok.startswith('+') else r'\\ &\quad{}')+tok,1)
 return s.replace(r'\tag',r'\end{aligned}\tag') if r'\tag' in s else s.replace(r'\]',r'\end{aligned}\]')
line(206,lambda s:longmath(s,r'+ 2 \delta',r'- \oint'))
line(208,lambda s:longmath(s,r'+ M_{xx}',r'+ Q_x',r'- \oint'))
def group(a,b):
 def convert(s):
  n=re.search(r'\\tag\{[^}]+\}',s)[0]
  return r'\[\begin{gathered}'+s.replace(n,'').replace('\\]\n\\[',r'\\')[2:-2]+r'\end{gathered}'+n+r'\]'
 block(a,b,convert)
for a in [210,212,214,246]:group(a,a+1)
for n in [221,222]:line(n,lambda s:longmath(s,r'- \oint'))
edit(655,('M_{mn}','M_{nn}'))
line(237,lambda s:longmath(s.replace('[I_0',r'\left[I_0').replace(r'\mathbf{q}]',r'q\right]').replace(r'\mathbf{Q}_n','Q_n'),r'+ (\mathbf{D}'))
line(239,lambda s:tall(vectors(s.replace(r'\phi_x \end',r'\phi_s \end'))))
line(240,lambda s:r'{\renewcommand{\arraystretch}{1.87}'+s+'}')
line(249,vectors)
line(251,r'\[(\Psi^1)^T = \{\psi_1^1\;\psi_2^1\;\dots\;\psi_n^1\}, \quad \Psi^2 = \begin{bmatrix} \psi_1^2 & 0 & \psi_2^2 & \dots & \psi_n^2 & 0 \\ 0 & \psi_1^2 & 0 & \psi_2^2 & \dots & \psi_n^2 \end{bmatrix}\]')
line(252,lambda s:s.replace(r'\quad',r'\;').replace(r', \;',r',\quad'))
line(257,lambda s:vectors(s).replace(r'\[',r'\[\begin{aligned} &').replace(r' + \begin',r'\\ &\quad + \begin').replace(r'\tag',r'\end{aligned}\tag'))
line(261,vectors)
for i in [654,655,656,659]:
 page(i,lambda s:s.replace(r'\Omega_c',r'\Omega_e').replace(r'\Gamma_c',r'\Gamma_e').replace(r'V_c',r'V_e'))
edit(658,(r'\Omega_x',r'\Omega_e'),(r'\Gamma_x',r'\Gamma_e'))
line(309,lambda s:s.replace(r'&= \frac',r'&= \underline{\frac').replace(' - z','} - z').replace(' - 2z','} - 2z'))
edit(661,(r'\dot{\mathbf',r'\hat{\mathbf'),('at time $t_s$,','at time $t$,'))
for i in [658,659,660,661]:
 page(i,lambda s:re.sub(r'\\Delta(?! t)',r'\\bm{\\Delta}',s))
# Keep page breaks away from the middle of sentences.
for i in [650,652,653]:
 f=re.search(r'\\bookfig[^\n]+',pages[i])[0]
 pages[i]=pages[i].replace(f+'\n\n','')
 pages[i-1]=pages[i-1].rstrip()+' \n'
 pos=pages[i].index('\n',pages[i].index('\n',pages[i].index('\n')+1)+1)
 pages[i]=pages[i][:pos]+'\n'+f+pages[i][pos:]
edit(661,('at time $t$,','at time $t_s$,'))
line(341,lambda s:s.replace(r'\phi_x',r'\phi_z').replace(r'\phi_y',r'\phi_x').replace(r'\phi_z',r'\phi_y').replace('w =','w &='))
line(345,lambda s:s.replace('Q_x','Q_n').replace(' = 0 '+r'\quad \text{along',' &= 0 '+r'\quad \text{along'))
line(354,lambda s:s.replace(r'\Omega_x',r'\Omega_e').replace(r'\psi_i',r'\varphi_i'))
ls=raw.splitlines()
def cap(n):return ls[n-1].split('} ',1)[1]
def row(n):return ls[n-1].removesuffix(r'\\').strip()
head=r'''&&\multicolumn{2}{c}{$1\times1$}&\multicolumn{2}{c}{$2\times2$}&\multicolumn{2}{c}{$4\times4$}&\multicolumn{2}{c}{$2\times2$}&\multicolumn{2}{c}{}\\
&&\multicolumn{2}{c}{Linear}&\multicolumn{2}{c}{Linear}&\multicolumn{2}{c}{Linear}&\multicolumn{2}{c}{Quadratic}&\multicolumn{2}{c}{Exact$^\ddagger$}\\
\cmidrule(lr){3-4}\cmidrule(lr){5-6}\cmidrule(lr){7-8}\cmidrule(lr){9-10}\cmidrule(lr){11-12}
$a/h$&Integ.'''+r'&$\bar w$&$\bar\sigma_x$'*5
rows='\n'.join(('& ' if row(i).startswith('M') else '')+row(i) for i in range(364,387,2))
note=r'''\par\smallskip\begin{minipage}{\linewidth}\footnotesize
$^\dagger\bar w=wEh^3\times 10^2/q_0a^4$, $\bar\sigma_x=\sigma_x(A,A,\pm h)h^2/q_0a^2$,
$A=\tfrac14 a$ ($1\times 1$ linear), $\tfrac18 a$ ($2\times 2$ linear), $\tfrac1{16} a$ ($4\times 4$ linear), $0.05283a$ ($2\times 2$ quadratic).\\
$^\ddagger$ From Reddy (2002).\end{minipage}'''
block(359,391,table('12.5.1',cap(359).replace('stresses of','stresses$^\\dagger$ of'),'@{}l'+'c'*11+'@{}',head,rows,r'\footnotesize\setlength{\tabcolsep}{4.8pt}',note))
block(395,398,r'''\begin{center}
\begin{tabular}{ccc}\toprule
$2\times 2$ Q4 & $4\times 4$ Q4 & $2\times 2$ Q9 \\\midrule
$0.125a$ & $0.0625a$ & $0.05283a$\\\bottomrule
\end{tabular}
\end{center}''')
block(418,429,r'''\begin{center}\small
\begin{tabular}{llcccc}\toprule
\multicolumn{2}{l}{Element type}&\multicolumn{4}{c}{Location $A$}\\
\cmidrule(lr){3-6}
\multicolumn{2}{l}{Mesh for CPT \& SDT(L)}&$1\times 1$&$2\times 2$&$4\times 4$&$8\times 8$\\
\multicolumn{2}{l}{Mesh for SDT(Q)}&&$1\times 1$&$2\times 2$&$4\times 4$\\\midrule
CPT model&&$0.05635a$&$0.02817a$&$0.01409a$&$0.03125a$\\
SDT model&linear&$0.25a$&$0.125a$&$0.0625a$&$0.03125a$\\
&quadratic&---&$0.1057a$&$0.0528a$&$0.02642a$\\\bottomrule
\end{tabular}
\end{center}''')
edit(664,(r'\sigma_x = \sigma_y',r'\bar{\sigma}_x = \sigma_x'),(r'\emph{a}/\emph{h}','$a/h$'),(r'\emph{A}','$A$'))
block(432,435,'')
head=r'''&&\multicolumn{2}{c}{Displacement model}\\
&Displacement&\multicolumn{2}{c}{(SDT; $a/h=10$)}\\
\cmidrule(lr){3-4}
Mesh&model (CPT)&Linear&Quadratic'''
d=r'\multicolumn{4}{c}{\itshape Center deflection $\bar w$}'
s=r'\midrule\multicolumn{4}{c}{\itshape Center stress $\bar\sigma_{xx}$}'
rows='\n'.join([d,row(447),row(449),row(451),'Analytical & 0.1266&&',s,row(455),r'$2\times2$ &1.415&1.142&1.321',r'$4\times4$ &1.381&1.333&1.345'])
block(440,460,table('12.5.2',cap(440),'cccc',head,rows,r'\small\setlength{\tabcolsep}{12pt}'))
rows='\n'.join([d,row(478),row(480),row(482),r'Exact$^\dagger$&0.9225&\multicolumn{2}{c}{1.215}',s,row(488),row(490),row(492),r'Exact$^\dagger$&7.595&\multicolumn{2}{c}{7.512}'])
block(471,497,table('12.5.3',cap(471),'cccc',head,rows,r'\small\setlength{\tabcolsep}{12pt}',r'\par\smallskip\footnotesize $^\dagger$From Reddy (2002); $H=D_{12}+2D_{66}$.'))
rows='\n'.join([r'\multirow{6}{*}{SDT}'+row(511)[3:],*['& '+row(i) for i in range(513,522,2)],r'\midrule '+row(523),'CPT(C) & '+row(525),row(527).replace('CPT(C)','CPT(N)'),*[row(i) for i in range(529,536,2)]])
block(508,538,table('12.5.4',cap(508),'ccccc',row(510),rows,r'\small\setlength{\tabcolsep}{13pt}',r'\par\smallskip\footnotesize '+row(538)))
for i in range(662,668):
 page(i,lambda s:s.replace('$v =',r'$\nu =').replace(' v^2',r' \nu^2').replace('v_{',r'\nu_{'))
edit(668,('M}_{ty}','M}_{yy}'))
edit(669,(r'\textbf{12.',r'\problem{12.'),(r'\section{Summary}',r'\clearpage\section{Summary}'))
edit(659,(r'\epsilon',r'\varepsilon'))
edit(666,(r'\gamma_{zz}',r'\gamma_{yz}'),(r'\begin{table}[htbp]',r'\begin{table}[H]'),(r'\quad G_{12}',r'\; G_{12}'))
edit(667,(r'\begin{table}[htbp]',r'\begin{table}[H]'))
edit(668,(r'\bookfig',r'\clearpage\bookfig'))
def pair12(a,b):
 return r'''\begin{figure}[H]\centering
\begin{minipage}[b]{.489\linewidth}\centering
\input{figures/fig-P12.%d}\figcap{P12.%d}{}
\end{minipage}\hfill
\begin{minipage}[b]{.489\linewidth}\centering
\input{figures/fig-P12.%d}\figcap{P12.%d}{}
\end{minipage}
\end{figure}'''%(a,a,b,b)
block(569,583,r'\clearpage\bookfig{P12.2}{}'+'\n'+pair12(3,4)+'\n'+pair12(5,6))
block(586,592,pair12(7,8)+'\n'+pair12(9,10))
line(601,'')
line(607,'')
edit(671,(r'\begin{enumerate}',r'\begingroup\small\begin{enumerate}'),('Engineering}, 21','Engineering}, \\textbf{21}'),('Computations}, 7','Computations}, \\textbf{7}'))
edit(672,(r'\end{enumerate}',r'\end{enumerate}\endgroup'))
page(672,lambda s:re.sub(r'(?<=[ ,])(\d+)-(\d+),',r'\1--\2,',s))
edit(669,(r'\clearpage\section{Summary}',r'\section{Summary}'))
edit(670,(r'\clearpage\bookfig',r'\bookfig'))
edit(672,('Vol. 4, Frederick','Vol. 4, Frederick'))
for i in list(pages):
 if i>672:del pages[i]
from finalize import finish
finish()
