from base import *
block(16,20,r'''\[\begin{aligned}
\text{Slow (inertial effects are negligible)}&:\quad \mathbf{v}\cdot\nabla\mathbf{v}\approx 0\\
\text{Viscous}&:\quad\mu\ne0\\
\text{Incompressible}&:\quad\frac{D\rho}{Dt}=0\qquad(\rho=\text{constant})
\end{aligned}\]''')
edit(586,(r'tensor $\sigma$',r'tensor $\bm\sigma$'),(r'tensor $\tau$',r'tensor $\bm\tau$'))
line(46,lambda s:s.replace(r' && \text{on } \Gamma','').replace(r'\end{aligned}',r'\end{aligned}\quad\text{on }\Gamma'))
line(83,vectors)
line(87,lambda s:vectors(s).replace(r'\frac',r'\dfrac').replace(r' \\ ',r' \\[6pt] '))
edit(589,('Omega_x','Omega_e'),('Gamma_x','Gamma_e'))
line(102,lambda s:r'{\renewcommand{\arraystretch}{1.3}\[\begin{gathered}'+vectors(s[2:]).replace(r' \\ [',r' \\ {}[').replace(r'\end{Bmatrix} +',r'\end{Bmatrix}\\[4pt]{}+').replace(r'\tag',r'\end{gathered}\tag')+'}')
line(108,lambda s:s.replace('pmatrix','Bmatrix'))
edit(593,(r'\delta_{i\lambda}',r'\delta_{v_x}'),(r'\delta_{v\lambda}',r'\delta_{v_y}'),(r'10.3, 10\emph{a}','10.3.10a'),(r'10.3, 10\emph{b}','10.3.10b'))
for n in (158,159):line(n,lambda s:s.replace(r'\[0 =',r'\[\begin{aligned}0 &=').replace(r' - \int',r' \\ &\quad - \int').replace(r'\tag',r'\end{aligned}\tag'))
def join(s):
 tag=re.search(r'\\tag\{.*?\}',s)[0]
 return r'\[\begin{aligned}'+s[2:-2].replace(tag,'').replace('\\]\n\\[',r' \\ ').replace(' = ',' &= ')+r'\end{aligned}'+tag+r'\]'
block(162,163,join)
block(182,183,lambda s:join(s).replace(r'\dd x \\',r'\dd\mathbf x \\'))
line(200,lambda s:vectors(s.replace(r'\left\{ ','').replace(r' \right\}','')).replace(r' \\ [',r' \\ {}['))
line(202,lambda s:s.replace(' [K', ' {}[K'))
edit(595,('D}_l','D}_1'))
edit(596,(r'\mathbf{K}_e +',r'\mathbf{K}_v +'),(r'\hat{\mathbf{K}}\Delta_s',r'\tilde{\mathbf{K}}\Delta_s'),(r'\hat{\mathbf{K}}_s',r'\tilde{\mathbf{K}}_s'))
line(294,lambda s:s.replace('aligned','gathered').replace('&',''))
ls=raw.splitlines()
def cap(i):return ls[i-1].split('} ',1)[1]
def rows(a,b):
 return '\n'.join(re.sub(r'(?<![0-9.])(-?[0-9]+\.[0-9]+)',r'$\1$',v.removesuffix(r'\\').strip()) for v in ls[a-1:b] if v)
opts=r'\small\setlength{\tabcolsep}{5pt}'
block(300,326,table('10.6.1',cap(300),'c'*9,r'''&\multicolumn{2}{c}{$\gamma=1.0$}&\multicolumn{2}{c}{$\gamma=100$}&\multicolumn{2}{c}{$\gamma=10^8$}&\shortstack{Mixed\\model}&\\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(lr){6-7}
$x$ & \shortstack{Four\\-node}&\shortstack{Nine$^*$\\-node}&\shortstack{Four\\-node}&\shortstack{Nine\\-node}&\shortstack{Four\\-node}&\shortstack{Nine\\-node}&\shortstack{Nine\\-node}&\shortstack{Series\\solution}''',rows(305,323),opts,r'\par\smallskip\begin{minipage}{.97\linewidth}\footnotesize $^*$'+ls[325][1:]+r'\end{minipage}'))
edit(604,('10^6','10^8'))
edit(607,('10^6','10^8'))
block(366,411,table('10.6.2',cap(366),'c'*9,r'''\multicolumn{3}{c}{$v_x(0,y)$}&\multicolumn{3}{c}{$v_x(0.18,y)$}&\multicolumn{3}{c}{$v_x(0.36,y)$}\\
\cmidrule(lr){1-3}\cmidrule(lr){4-6}\cmidrule(lr){7-9}
$\bar y$& FEM & Analy. & $\bar y$& FEM & Analy. & $\bar y$& FEM & Analy.''',rows(371,387),opts,r'''
\par\smallskip
\begin{tabular}{rrr@{\hspace{2.1em}}rrrr}\toprule
\multicolumn{3}{c}{Analytical solution}&\multicolumn{4}{c}{FEM Solution}\\
\cmidrule(lr){1-3}\cmidrule(lr){4-7}
$\bar x$&$\bar P(x,0)$&$-\sigma_{xy}(x,0)$&$\bar x$&$\bar y$&$\bar P$&$-\sigma_{xy}$\\\midrule
'''+rows(391,409).replace('&  &','&').replace('\n',' \\\\\n')+r'''\\\bottomrule
\end{tabular}\par\smallskip
$\bar x=10x,\qquad\bar y=y\times 10^4,\qquad\bar P=P\times10^{-2}.$'''))
block(437,455,table('10.6.3',cap(437),'crrrr',r'''&\multicolumn{2}{c}{Mesh: $8\times8$L4}&\multicolumn{2}{c}{Mesh: $4\times4$Q9}\\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}
$y$ & $\gamma=10^2$ & $\gamma=10^8$ & $\gamma=10^2$ & $\gamma=10^8$''',rows(442,454),r'\small\setlength{\tabcolsep}{12pt}'))
block(475,515,table('10.6.4',cap(475),'crrrrrr',r'''&$t=0.01$&$t=0.01$&$t=0.05$&$t=0.05$&$t=0.10$& Steady\\
$y$&$\Delta t=0.01$&$\Delta t=0.001$&$\Delta t=0.01$&$\Delta t=0.001$&$\Delta t=0.01$&state''',rows(478,514),opts))
edit(609,(r'\{DX\}',r'[DX]'),(r'\{DY\}',r'[DY]'),(r'\{0.0625','[0.0625'),(r'5\}\]',r'5]\]'))
edit(610,(r'\section{Summary}',r'''\bookfig{10.6.12}{Evolution of the horizontal velocity $v_x(0.5,y,t)$ inside a wall-driven cavity.}
\section{Summary}'''))
for a,b,ns in [(600,601,[297]),(601,602,[332,335]),(602,603,[346]),(606,607,[425,427,430]),(608,609,[463])]:
 for n in ns:
  i=a if ls[n-1] in pages[a] else b
  edit(i,(ls[n-1]+'\n',''))
 pages[a]=pages[a].rstrip()+'\n'
 pages[b]=re.sub(r'%\n\n+',r'%\n',pages[b])
 j=pages[b].find('\n',pages[b].index('}%\n')+3)
 if b==601:
  j=pages[b].index(r'\begin{table}')
  m=pages[b].index(r'\end{table}')+11
  v=pages[b][j:m]
  pages[b]=pages[b][:j]+pages[b][m:].lstrip()
  j=pages[b].index('\n\n',j)
  pages[b]=pages[b][:j]+'\n\n'+v+pages[b][j:]
 pages[b]=pages[b][:j]+'\n\n'+'\n\n'.join(ls[n-1] for n in ns)+pages[b][j:]
for i in (605,607):pages[i]+='\n\\clearpage\n'
edit(610,(r'\section{Summary}',r'\clearpage\section{Summary}'))
def duo(i,k,l):
 a=r'\bookfig{P10.'+str(k)+'}{}'
 b=r'\bookfig{P10.'+str(l)+'}{}'
 assert a+'\n\n'+b in pages[i]
 edit(i,(a+'\n\n'+b,r'''\begin{figure}[htbp]\centering
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P10.%s}\figcap{P10.%s}{}\end{minipage}\hfill
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P10.%s}\figcap{P10.%s}{}\end{minipage}
\end{figure}'''%(k,k,l,l)))
for i in (611,612,613):
 page(i,lambda s:re.sub(r'(?m)^Figure (P10\.\d+)',r'\\bookfig{\1}{}',re.sub(r'(?m)^(10\.\d+)\. ',r'\\problem{\1} ',s.replace(r'\textbf{10.',r'\problem{10.'))))
duo(611,5,6)
duo(612,8,9)
edit(612,(r'.49\linewidth}\centering\input{figures/fig-P10.8',r'.337\linewidth}\centering\input{figures/fig-P10.8'),(r'.49\linewidth}\centering\input{figures/fig-P10.9',r'.65\linewidth}\centering\input{figures/fig-P10.9'))
for i in range(528,531):line(i,lambda s:re.sub(r'\\quad \((.)\)',r'\\tag{\1}',s))
line(532,lambda s:s.replace(r'\[',r'\[\begin{aligned}').replace(' = ',' &= ').replace(r', \quad \sigma_{zz}',r'\\\sigma_{zz}').replace(r'\quad (4)',r'\end{aligned}\tag{4}'))
edit(607,('\\clearpage\n',''))
edit(608,('\\end{table}',r'\end{table}\clearpage'))
edit(610,(r'\clearpage\section{Summary}',r'\section{Summary}'))
edit(611,(r'\backsection{Problems}',r'\clearpage\backsection{Problems}'))
edit(609,(r'\begin{table}',r'\clearpage\begin{table}'))
edit(610,(r'\section{Summary}',r'\clearpage\section{Summary}'))
edit(613,(r'\begin{enumerate}',r'{\small\begin{enumerate}'),(r'\end{enumerate}',r'\end{enumerate}}'))
edit(611,(r'\quad \sigma_{\theta\theta} &=',r'\qquad &\sigma_{\theta\theta} &='),(r'\quad \sigma_{rz} &=',r'\qquad &\sigma_{rz} &='))
edit(600,('),  v_y',r'),\qquad v_y'))
edit(610,(r'\clearpage\section{Summary}',r'\section{Summary}'),(r'\bookfig{10.6.12}',r'\clearpage\bookfig{10.6.12}'))
edit(612,(r'\begin{figure}[htbp]',r'\begin{figure}[H]'),(r'\bookfig{P10.7}{}',r'\begin{figure}[H]\centering\input{figures/fig-P10.7}\figcap{P10.7}{}\end{figure}'))
edit(613,(r'\bookfig{P10.10}',r'\clearpage\bookfig{P10.10}'))
for i in list(pages):
 if i>613:del pages[i]
from finalize import finish
finish()
