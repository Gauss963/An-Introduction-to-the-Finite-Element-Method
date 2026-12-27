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
for i in list(pages):
 if i>137:del pages[i]
from finalize import finish
finish()
