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
for i in list(pages):
 if i>600:del pages[i]
from finalize import finish
finish()
