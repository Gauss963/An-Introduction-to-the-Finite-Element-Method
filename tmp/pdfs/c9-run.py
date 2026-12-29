from base import *
edit(535,(r'\bookfig{9.2.1}',r'\bookfig{9.2.1}'))
edit(539,('x_0','s_0'),('x_1','s_1'),('x_2','s_2'))
edit(540,('L_2L_3(3L_3 - 1),','L_2L_3(3L_2 - 1),'))
edit(538,('Fig.~9.2.4(a)','Fig. 9.2.4(a)'))
edit(542,('screendipity','serendipity'),('finite elements:','finite elements.'))
edit(543,(r' & (9.2.21)',''),(r'\end{aligned}\]',r'\end{aligned}\tag{9.2.21}\]'))
block(132,135,r'''\topic{Linear ($p=1$)}
\[\begin{aligned}
\begin{bmatrix}\psi_1&\psi_3\\\psi_2&\psi_4\end{bmatrix}
&=\begin{Bmatrix}1-\dfrac{x}{a}\\[5pt]\dfrac{x}{a}\end{Bmatrix}
 \begin{Bmatrix}1-\dfrac{y}{b}&\dfrac{y}{b}\end{Bmatrix}\\
&=\begin{bmatrix}
\left(1-\dfrac{x}{a}\right)\left(1-\dfrac{y}{b}\right)&
\left(1-\dfrac{x}{a}\right)\dfrac{y}{b}\\[6pt]
\dfrac{x}{a}\left(1-\dfrac{y}{b}\right)&\dfrac{x}{a}\dfrac{y}{b}
\end{bmatrix}
\end{aligned}\tag{9.2.22}\]
\topic{Quadratic ($p=2$)}''')
line(136,lambda s:s.replace(r'\frac{\left',r'\dfrac{\left').replace(r'\frac{x',r'\dfrac{x').replace(r'\frac{y',r'\dfrac{y').replace(r' \\ \dfrac',r' \\[7pt] \dfrac'))
line(140,lambda s:r'{\small '+s+'}')
line(141,r'\topic{$p$th Order}')
line(142,vectors)
edit(546,(r' & (9.2.28)',''),(r'\end{aligned}\]',r'\end{aligned}\tag{9.2.28}\]'),('2, 3, ..., 8',r'$2,3,\ldots,8$'),('of the\n\n','of the\n'))
edit(548,(r' \tag{9.2.33}',''),(r'\end{aligned}\]',r'\end{aligned}\tag{9.2.33}\]'))
line(179,lambda s:r'{\small '+s+'}')
block(183,187,lambda s:r'{\small '+s+'}') if False else None
edit(548,(r'\[\begin{aligned}',r'{\small \[\begin{aligned}'),(r'33}\]',r'33}\]}'))
ls=raw.splitlines()
def col(n):return ls[n-1].split(' & ')[1].strip()
def txt(n):return ls[n-1].split(' & ')[0].strip()
def cell(n):return ls[n-1].split(' & ')[0].strip().removesuffix(r' \\')
rows=[r'\multicolumn{3}{l}{\bfseries Lagrange element}',
      ls[197].removesuffix(r' \\'),r'\addlinespace\emph{Quadratic} & '+col(200).replace(r'\frac{1}{2}',r'\frac{1}{4}')+r' & Corner node $i$',
      '&'+cell(201)+r' & Side node $i$, $\xi_i=0$','&'+cell(202)+r' & Side node $i$, $\eta_i=0$',
      '&'+cell(203)+r' & Interior node $i$',r'\addlinespace\multicolumn{3}{l}{\bfseries Serendipity element}',
      r'\emph{Quadratic}&'+col(207)+r' & Corner node $i$','&'+cell(208)+r' & Side node $i$, $\xi_i=0$',
      '&'+cell(209)+r' & Side node $i$, $\eta_i=0$',r'\addlinespace\multicolumn{3}{l}{\bfseries Hermite cubic element}']
for n,cnt in [(215,4),(227,3)]:
 rows+=[r'\addlinespace '+cell(n-2)+r' &\multicolumn{2}{l}{'+col(n)+'}']
 for j in range(cnt):rows+=[r'\enspace '+txt(n+j*2)+r'&\multicolumn{2}{l}{'+col(n+j*2+2)+'}']
rows+=[r'\addlinespace &\multicolumn{2}{l}{'+col(235)+'}']
block(193,238,table('9.2.1',ls[192].split(' ',1)[1].replace(r'\textsuperscript{1}',r'$^\dagger$'),'@{}lll@{}',ls[194].removesuffix(r' \\'),'\n'.join(rows),r'\footnotesize\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.34}',r'\par\smallskip\begin{minipage}{\linewidth}\footnotesize '+ls[237].replace(r'\textsuperscript{1}',r'$^\dagger$')+r'\end{minipage}'))
edit(549,('\\end{table}\n\nof', '\\end{table}\nof'))
edit(550,(r'\Omega_c',r'\Omega_e'),('element.}\n\ndimension','element.}\ndimension'))
edit(551,(r' \tag{9.3.2}',''),(r'\end{aligned}\]',r'\end{aligned}\tag{9.3.2}\]'),('Gauss-Legendre','Gauss--Legendre'),('mesh.}\n\nwhere','mesh.}\nwhere'))
edit(552,('^c','^e'),('used. (9.3.4)',r'used. \hfill(9.3.4)'))
def fracmat(s):return vectors(s).replace(r'\begin{aligned}[J]',r'\begin{aligned}{}[J]').replace(r'\frac',r'\dfrac').replace(r' \\ ',r' \\[7pt] ')
for n in (297,299,301,313):line(n,fracmat)
edit(553,(r'\end{bmatrix}',r'\end{bmatrix}^e'))
edit(555,(r'$\Omega_R$',r'$\hat\Omega_R$'),('$.}\n\nopposite','$.}\nopposite'))
for n in (336,341,346):line(n,fracmat)
edit(556,(r'\frac{1}{3}\xi',r'\frac{1}{2}\xi'),(r'= \sim \left',r'= -\left'),('dr_1',r'\dd r_1'),('dr_2',r'\dd r_2'))
line(357,fracmat(r'''\[\begin{Bmatrix} \frac{\partial\psi_i^e}{\partial x} \\ \frac{\partial\psi_i^e}{\partial y} \end{Bmatrix}
=[J]^{-1}\begin{Bmatrix} \frac{\partial\psi_i^e}{\partial \xi} \\ \frac{\partial\psi_i^e}{\partial \eta} \end{Bmatrix}
\equiv[J^*]\begin{Bmatrix} \frac{\partial\psi_i^e}{\partial \xi} \\ \frac{\partial\psi_i^e}{\partial \eta} \end{Bmatrix}\tag{9.3.17}\]'''))
edit(558,(r'\sum_{J=1}^M',r'\sum_{I=1}^M'),(r'\xi_J',r'\xi_I'),('W_J W_J','W_I W_J'),('$W_J$ and','$W_I$ and'))
for i in list(pages):
 if i>558:del pages[i]
from finalize import finish
finish()
