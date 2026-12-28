from base import *
block(11,37,r'''\begin{table}[H]
\centering\tabcap{8.1.1}{Some examples of the Poisson equation}
\small
$\displaystyle -\nabla\cdot(k\nabla u)=f\text{ in }\Omega$\\[4pt]
$\begin{aligned}
\text{Natural boundary condition:}\quad &k\frac{\partial u}{\partial n}+\beta(u-u_\infty)=q\text{ on }\Gamma_q\\
\text{Essential boundary condition:}\quad &u=\hat u\text{ on }\Gamma_u
\end{aligned}$\par\medskip
\footnotesize\setlength{\tabcolsep}{3pt}
\begin{tabularx}{\linewidth}{@{}*{4}{>{\raggedright\arraybackslash}X}>{\raggedright\arraybackslash}p{3.25cm}@{}}
\toprule
Field of application & Primary variable $u$ & Material constant $k$ & Source variable $f$ & Secondary variables $q$, $\frac{\partial u}{\partial x}$, $\frac{\partial u}{\partial y}$ \\
\midrule
Heat transfer & Temperature $T$ & Conductivity $k$ & Heat source $g$ & Heat flow due to conduction $k\frac{\partial T}{\partial n}$\newline convection $h(T-T_\infty)$ \\
\addlinespace
Irrotational flow of an ideal fluid & Stream function $\psi$ & Density $\rho$ & Mass production $\sigma$ & Velocities\newline
$\frac{\partial\psi}{\partial x}=-v$\newline $\frac{\partial\psi}{\partial y}=u$\\
\addlinespace
 & Velocity potential $\phi$ & Density $\rho$ & Mass production $\sigma$ & $\frac{\partial\phi}{\partial x}=u$\newline $\frac{\partial\phi}{\partial y}=v$\\
\addlinespace
Groundwater flow & Piezometric head $\phi$ & Permeability $K$ & Recharge $f$\newline (pumping, $-f$) & Seepage $q=k\frac{\partial\phi}{\partial n}$\newline Velocities\newline $u=-k\frac{\partial\phi}{\partial x}$\newline $v=-k\frac{\partial\phi}{\partial y}$\\
\addlinespace
Torsion of cylindrical members & Stress function $\Psi$ & $k=1$\newline $G={}$shear modulus & $f=2$\newline $\theta={}$angle of twist per unit length & $G\theta\frac{\partial\Psi}{\partial x}=-\sigma_{yz}$\newline $G\theta\frac{\partial\Psi}{\partial y}=\sigma_{xz}$\\
\addlinespace
Electrostatics & Scalar potential $\phi$ & Dielectric constant $\epsilon$ & Charge density $\rho$ & Displacement flux density $D_n$\\
\addlinespace
Magnetostatics & Magnetic potential $\phi$ & Permeability $\mu$ & Charge density $\rho$ & Magnetic flux density $B_n$\\
\addlinespace
Membranes & Transverse deflection $u$ & Tension in membrane $T$ & Transversely distributed load & Normal force $q$\\
\bottomrule
\end{tabularx}
\end{table}''')
move(422,r'\bookfig','element).}',421,'The representation')
edit(422,('%\n\n','%\n'))
for n in (114,120):
 line(n,lambda s:s.replace('0 =','0 &=').replace(r'\\ -',r'\\ &\quad{}-'))
for n in (131,133):line(n,lambda s:s.replace('l^e(w)','I^e(w)',1))
line(141,vectors)
line(145,lambda s:s.replace(r'\left\{',r'\left[').replace(r'\right\}',r'\right]'))
line(162,lambda s:s.replace(r'\[0 =',r'\[\begin{aligned}0 &=').replace(r'+ \frac{\partial w}{\partial y}',r'\right.\\&\quad\left.{}+ \frac{\partial w}{\partial y}').replace(r'+ a_{00}',r'\right.\\&\quad\left.{}+ a_{00}').replace(r'\tag',r'\end{aligned}\tag'))
edit(426,(r'\Gamma_i',r'\Gamma_e'),('[u^e]',r'\{u^e\}'))
edit(425,(r'\left[ \begin{array}',r'\left\{ \begin{array}'),(r'\end{array} \right]',r'\end{array} \right\}'))
edit(426,(r'substitution of $\psi_i',r'substitution of $\psi_1'))
for n in (211,244,249):line(n,vectors)
move(428,r'\bookfig','meshes.}',428,'Inverting the coefficient')
edit(428,('}$),\n\n','}$),\n'))
line(253,lambda s:vectors(s).replace(r'\{1 - x - y\}',r'[1\quad x\quad y]').replace(r'} = \frac',r'}\\ &= \frac').replace('(11','[11').replace('3y)','3y]').replace(r', \psi_',r'\quad\psi_'))
line(257,lambda s:s.replace(r'\begin{aligned}',r'\begin{gathered}').replace(r'\end{aligned}',r'\end{gathered}').replace('&=','=').replace(r', &',r',\quad').replace('& 2A','2A'))
edit(431,('^c','^e'))
edit(430,(r'\{1 \ x \ y\}',r'[1\quad x\quad y]'))
move(432,r'\bookfig','elements.}',432,'Here we consider')
edit(432,('%\n\n','%\n'))
line(280,lambda s:s.replace(r'{b} - \frac',r'{b} + \frac',1).replace('+ u_3',r'\\ &\quad{}+ u_3',1))
line(296,vectors)
line(312,lambda s:s.replace('c_8y^2','c_8yx^2'))
move(435,r'\bookfig','element.}',434,'A quadratic triangular')
edit(435,('%\n\n','%\n'))
line(298,lambda s:s.replace(r'\bar{x}_i, \bar{y}_i) = 1',r'\bar{x}_1, \bar{y}_1) = 1'))
edit(436,(r'\Omega_\alpha',r'\Omega_e'))
line(366,lambda s:s.replace(r'\[2A',r'\[\begin{gathered}2A').replace(r'\quad \beta_1',r'\\ \beta_1').replace(r'\quad \gamma_1',r'\\ \gamma_1').replace(r'\]',r'\end{gathered}\]'))
for n in [369,371,373]:line(n,vectors)
move(438,r'\bookfig','8.2.2.}',437,r'\examplehead')
edit(438,('%\n\n','%\n'),('^c','^e'),('[f^e]',r'\{f^e\}'))
line(378,r'\begin{center}\input{figures/fig-8.2.10-order}\end{center}')
edit(439,('a_{ij}^* = a_{i2}^* = k_c','a_{11}^e = a_{22}^e = k_e'),(r'\Omega_c',r'\Omega_e'))
move(440,r'\bookfig','systems.}',439,'When the data')
edit(440,('%\n\n','%\n'),('f_c','f_e'),(r'\frac{ab}{3}',r'\frac{a}{3}\frac{b}{3}'))
edit(441,('^c','^e'))
for i in list(pages):
 if i>441:del pages[i]
from finalize import finish
finish()
