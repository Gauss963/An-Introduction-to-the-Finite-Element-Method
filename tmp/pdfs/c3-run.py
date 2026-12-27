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
for i in list(pages):
 if i>126:del pages[i]
from finalize import finish
finish()
