from base import *
edit(42,(r'\frac{x}{\dd x} \frac',r'x\frac'),('= & -','&= -'))
line(59,lambda s:r'{\small '+s+'}')
line(75,lambda s:s[:-1]+r'\footnote{'+raw.splitlines()[84][1:]+'}')
line(85,'')
line(88,'')
line(83,lambda s:raw.splitlines()[87]+'\n'+s)
page(43,lambda s:s.rstrip()+'\n')
edit(44,('%\n\n\n','%\n'))
for i in [43,44]:
 page(i,lambda s:s.replace(r'\hat{e}',r'\hat{\mathbf{e}}').replace(r'\hat{x}',r'\hat{\mathbf{x}}'))
edit(42,(r'{d\phi',r'{\dd\phi'))
block(142,147,'')
line(139,lambda s:raw.splitlines()[145]+'\n'+s)
edit(47,('%\n\n','%\n'),(r'\hat{n}',r'\hat{\mathbf n}'),('A General First-Order Equation:',r'\emph{A General First-Order Equation:}'),('A General Second-Order Equation:',r'\emph{A General Second-Order Equation:}'),('and initial conditions:',r'and \emph{initial conditions}:'),('equation and boundary conditions:',r'equation and \emph{boundary conditions}:'))
for n in [154,157]:
 line(n,lambda s:s.replace(r'\[\frac',r'\[a\frac'))
edit(50,(r'\int_{\Omega} \nabla  F \dd x \dd y \equiv ',''),(r'\int_{\Omega} \nabla\cdot  \mathbf{G} \dd x \dd y \equiv ',''))
edit(46,('and boundary conditions:',r'and \emph{boundary conditions}:'))
edit(50,(r'\cdot F \dd s',r'F\,\dd s'))
edit(51,(r'\oint_{\Gamma} Q',r'\int_{\Gamma} Q'))
line(299,lambda s:s.replace(r"\epsilon v \frac{\partial F}{\partial u'}",r"\epsilon v' \frac{\partial F}{\partial u'}").replace(r'\partial u^2} + \dots',r"\partial {u'}^2} + \dots"))
edit(54,('The first variation',r'The \emph{first variation}'))
line(325,lambda s:s.replace(r'\int_a^b \left[',r'\int_{\Omega} \left[').replace(r'\int_a^b Q \delta u \dd x',r'\int_{\Gamma} Q \delta u \dd s'))
line(333,lambda s:s.replace('$. A simple','$.} A simple')[:-1])
line(392,'')
line(395,r'''\[\begin{aligned}
0=\int_{\Omega}&\biggl\{\left[\frac{\partial F}{\partial u}-\frac{\partial}{\partial x}
 \left(\frac{\partial F}{\partial u_x}\right)-\frac{\partial}{\partial y}
 \left(\frac{\partial F}{\partial u_y}\right)\right]\delta u\\
 &+\left[\frac{\partial F}{\partial v}-\frac{\partial}{\partial x}
 \left(\frac{\partial F}{\partial v_x}\right)-\frac{\partial}{\partial y}
 \left(\frac{\partial F}{\partial v_y}\right)\right]\delta v\biggr\}\,\dd x\,\dd y\\
 {}+\oint_\Gamma &\left[\left(\frac{\partial F}{\partial u_x}n_x+\frac{\partial F}{\partial u_y}n_y\right)\delta u
 +\left(\frac{\partial F}{\partial v_x}n_x+\frac{\partial F}{\partial v_y}n_y\right)\delta v\right]\,\dd s
\end{aligned}\tag{2.3.26}\]''')
edit(60,('coefficient of v','coefficient of $v$'),('-Q_u','-Q_a'))
edit(62,('Q_h','Q_b'),(r'\hat{\mathbf{f}}',r'\hat{\mathbf{t}}'),(r'\hat{l}_i',r'\hat{t}_i'))
edit(63,(r'\lambda \varepsilon_{ij}',r'\lambda \varepsilon_{ii}'))
edit(64,(r'\hat{i}_i',r'\hat{t}_i'),('u_{i,j} u_{k,k}','u_{i,i} u_{k,k}'),(')_j',')_{,j}'),(')_i',')_{,i}'),('u_{k,k} - f','u_{k,ki} - f'),(r'u_{k,k} \delta u_i',r'u_{k,ki} \delta u_i'),('u_{i,ji}','u_{i,jj}'))
for n in [486,490,492,494,498]:
 t=raw.splitlines()[n-1][:10]
 page(64,lambda s:re.sub(r'^'+re.escape(t)+r'.*$',lambda m:r'{\small '+m[0]+'}',s,flags=re.M) if n!=494 else s)
line(508,r'''\[\begin{Bmatrix}
\sigma_{xx}\\ \sigma_{yy}\\ \sigma_{zz}\\ \sigma_{yz}\\ \sigma_{xz}\\ \sigma_{xy}
\end{Bmatrix}
=\begin{bmatrix}
C_{11}&C_{12}&C_{13}&0&0&0\\
C_{12}&C_{22}&C_{23}&0&0&0\\
C_{13}&C_{23}&C_{33}&0&0&0\\
0&0&0&C_{44}&0&0\\
0&0&0&0&C_{55}&0\\
0&0&0&0&0&C_{66}
\end{bmatrix}
\begin{Bmatrix}
\varepsilon_{xx}\\ \varepsilon_{yy}\\ \varepsilon_{zz}\\ \gamma_{yz}\\ \gamma_{xz}\\ \gamma_{xy}
\end{Bmatrix}\tag{2.3.48a}\]''')
line(509,lambda s:r'where $\gamma_{xy}=2\varepsilon_{xy}$, $\gamma_{xz}=2\varepsilon_{xz}$, and $\gamma_{yz}=2\varepsilon_{yz}$ '+s[s.index('are the engineering'):])
line(510,r'''\[\begin{aligned}
 C_{11}&=\frac{1-\nu_{23}\nu_{32}}{E_2 E_3\Delta},\qquad
 C_{12}=\frac{\nu_{21}+\nu_{31}\nu_{23}}{E_2 E_3\Delta}
       =\frac{\nu_{12}+\nu_{32}\nu_{13}}{E_1 E_3\Delta}\\
 C_{13}&=\frac{\nu_{31}+\nu_{21}\nu_{32}}{E_2 E_3\Delta}
       =\frac{\nu_{13}+\nu_{12}\nu_{23}}{E_1 E_2\Delta}\\
 C_{22}&=\frac{1-\nu_{13}\nu_{31}}{E_1 E_3\Delta},\qquad
 C_{23}=\frac{\nu_{32}+\nu_{12}\nu_{31}}{E_1 E_3\Delta}
       =\frac{\nu_{23}+\nu_{21}\nu_{13}}{E_1 E_2\Delta}\\
 C_{33}&=\frac{1-\nu_{12}\nu_{21}}{E_1 E_2\Delta},\qquad
 C_{44}=G_{23}\quad C_{55}=G_{31}\quad C_{66}=G_{12}\\
 \Delta&=\frac{1-\nu_{12}\nu_{21}-\nu_{23}\nu_{32}-\nu_{31}\nu_{13}-2\nu_{21}\nu_{32}\nu_{13}}{E_1 E_2 E_3}
\end{aligned}\tag{2.3.48b}\]''')
edit(65,(r'\sigma_{xz} = \sigma_{zz}',r'\sigma_{xz} = \sigma_{zx}'))
line(519,lambda s:r'{\small '+s.replace(r'; \varepsilon',r'; &\varepsilon')+'}')
line(523,lambda s:s.replace('sigma_{yz}','sigma_{xz}',1).replace(r'\sigma_{xz}}{\partial x} + \frac{\partial \sigma_{yx}',r'\sigma_{xy}}{\partial x} + \frac{\partial \sigma_{yy}'))
edit(64,('u_{i,i} u_{k,ki}','u_{i,i} u_{k,k}'))
for i in [67,68]:
 page(i,lambda s:s.replace(r'\vec{\sigma}',r'\overleftrightarrow{\sigma}').replace(r'\vec{\epsilon}',r'\overleftrightarrow{\varepsilon}').replace(r'\hat{\mathbf{i}}',r'\hat{\mathbf{t}}').replace(r'\Gamma_x',r'\Gamma_\sigma').replace(r'\Gamma_\tau',r'\Gamma_\sigma').replace('_{t_0}', '_{t_1}'))
 page(i,lambda s:re.sub(r'\\quad \((2\.3\.\d+[ab]?)\) \\end\{aligned\}',r'\\end{aligned}\\tag{\1}',s))
edit(67,('work done on the body',r'\emph{work done on the body}'),('virtual work of',r'\emph{virtual work} of'),('stored in the body',r'\emph{stored in the body}'))
line(578,r'''\[\begin{aligned}
0 &= \int_{t_1}^{t_2}\biggl\{\int_0^L\left[A\rho \frac{\partial u}{\partial t}\frac{\partial\delta u}{\partial t}
 -A\sigma_{xx}\delta\left(\frac{\partial u}{\partial x}\right)+f\delta u\right]\dd x+P\delta u(L)\biggr\}\dd t\\
 &=\int_0^L\left[\int_{t_1}^{t_2}-\frac{\partial}{\partial t}\left(\rho A\frac{\partial u}{\partial t}\right)\delta u\,\dd t
 +\left.\rho A\frac{\partial u}{\partial t}\delta u\right|_{t_1}^{t_2}\right]\dd x\\
 &\quad+\int_{t_1}^{t_2}\biggl\{\int_0^L\left[\frac{\partial}{\partial x}(A\sigma_{xx})+f\right]\delta u\,\dd x
 -\left.(A\sigma_{xx}\delta u)\right|_0^L+P\delta u(L)\biggr\}\dd t\\
 &=-\int_{t_1}^{t_2}\biggl\{\int_0^L\left[\frac{\partial}{\partial t}\left(\rho A\frac{\partial u}{\partial t}\right)
 -\frac{\partial}{\partial x}(A\sigma_{xx})-f\right]\delta u\,\dd x\\
 &\hspace{12em} -(A\sigma_{xx}-P)\big|_{x=L}\delta u(L)\biggr\}\dd t
\end{aligned}\tag{2.3.66}\]''')
edit(69,(r'E \epsilon_{xx}',r'E \varepsilon_{xx}'))
edit(65,(r'\nu_{23}+\nu_{21}\nu_{13}}{E_1 E_2',r'\nu_{23}+\nu_{21}\nu_{13}}{E_1 E_3'))
block(611,630,lambda s:r'''\begin{table}[htbp]
\centering\small
\tabcap{2.4.1}{'''+s.splitlines()[0].split('} ',1)[1]+'}\n'+s.splitlines()[1]+r'''
\renewcommand{\arraystretch}{1.22}
\setlength{\tabcolsep}{4pt}
\begin{tabularx}{\linewidth}{@{}l>{\raggedright\arraybackslash}Xc>{\raggedright\arraybackslash}Xl@{}}
\toprule
Field & Primary variable $u$ & \shortstack{Coefficient*\\$a$} & Source term $f$ & \shortstack{Secondary\\variable $Q_0$}\\
\midrule
'''+ '\n'.join(v.replace('p^4','D^4') for v in s.splitlines() if v[0:1].isdigit()) +r'''
\bottomrule
\end{tabularx}
\par\smallskip\raggedright\footnotesize
'''+s.splitlines()[-1]+'\n'+r'\end{table}')
edit(72,(r'\delta I \equiv \int',r'\delta I \equiv \delta\int'))
block(650,657,r'''\[\begin{aligned}
\textit{Petrov--Galerkin method:}\quad & w_i=\psi_i\ne\phi_i\\
\textit{Galerkin’s method:}\quad & w_i=\phi_i\\
\textit{Least squares method:}\quad & w_i=\frac{\dd}{\dd x}\left(a(x)\frac{\dd\phi_i}{\dd x}\right)\\
\textit{Collocation method:}\quad & w_i=\delta(x-x_i)
\end{aligned}\tag{2.4.7}\]''')
edit(73,(r'- w f \right] \dd x \right\}',r'\right] - w f \right\}\dd x'))
edit(74,(r'-adu/',r'-a\dd u/'),(r'\cos i$',r'\text{cosine}$'))
edit(75,('_{x=0}^L','_{x=0}'))
edit(77,(r'= \delta \int_0^L a \left',r'= \delta \int_0^L \frac{a}{2} \left'))
line(767,lambda s:s.replace(r'\[\text',r'\[\begin{aligned}\text').replace('0 =','0 &=').replace('+ w(L)',r'\\ &\quad + w(L)').replace(r'\tag',r'\end{aligned}\tag'))
edit(71,(r'\renewcommand{\arraystretch}{1.22}',r'\par\renewcommand{\arraystretch}{1.26}'),(r'\begin{tabularx}',r'\noindent\begin{tabularx}'))
for i in [70,75]:edit(i,('adu/',r'a\dd u/'))
edit(79,(r'\[l(u)',r'\[I(u)'))
line(791,lambda s:s.replace(r'+ \left[ v',r'\\&\quad+ \left[ v'))
line(797,lambda s:s.replace(r'\[w(0)',r'\[\begin{gathered}w(0)').replace(r'\quad \left( b',r'\\ \left( b').replace(r'\tag',r'\end{gathered}\tag'))
line(822,lambda s:s.replace(r'\int_0^L \left[',r'\int_0^L v_1 \left\{').replace(r'q \right]',r'q \right\}'))
line(823,lambda s:s.replace(r'\dd x - ',r'\dd x \\&\quad - ').replace(r'\\ &\quad + v_1',r'+v_1'))
line(845,lambda s:s.replace(r'\[0 =',r'\[\begin{aligned}0 &=').replace('- v_1(L)',r'\\&\quad- v_1(L)').replace(r'\tag',r'\end{aligned}\tag'))
edit(82,(r'\phi_i',r'\phi_x'),('w_{-x}','w_{,x}'),('\\quad (2.4.33b)\n \\end{aligned}',r'\end{aligned}\tag{2.4.33b}'))
edit(83,(r'\[I((v_1',r'\[l((v_1'))
edit(84,(r'\ell(',r'l('))
line(890,lambda s:s.replace(r'\[0 =',r'\[\begin{aligned}0 &=').replace(r'- \int_{\Gamma_1}',r'\\&\quad - \oint_{\Gamma}').replace(r'\tag',r'\end{aligned}\tag'))
line(892,r'''{\small\[\begin{alignedat}{2}
\Gamma_1 &= \text{AB}\colon n_x=-1,\ n_y=0; &\quad &\text{heat flux is specified } q=\hat q(y)\\
\Gamma_2 &= \text{BC}\colon n_x=0,\ n_y=-1; &&\text{temperature is specified } T=T_0(x)\\
\Gamma_3 &= \text{CD}\colon n_x=1,\ n_y=0; &&\text{boundary exposed to ambient temperature } T_\infty\\
 & &&\text{(convection) } k\frac{\partial T}{\partial n}+\beta(T-T_\infty)=0\\
\Gamma_4 &= \text{DEFGHA}\colon &&\text{insulated boundary } \frac{\partial T}{\partial n}=0
\end{alignedat}\tag{2.4.49}\]}''')
edit(85,(r'\quad (2.4.50) \end{aligned}',r'\end{aligned}\tag{2.4.50}'))
edit(86,('l(T) =','I(T) ='))
edit(87,('[K][c]',r'[K]\{c\}'),(r'\mathbf{K}c',r'\mathbf{K}\mathbf{c}'))
for i in list(pages):
 if i>89:del pages[i]
from finalize import finish
finish()
