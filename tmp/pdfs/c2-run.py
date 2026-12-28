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
edit(84,('HA, as indicated','HA, as indicated in Fig.~2.4.3. The governing equation is'))
line(887,'')
edit(89,(r'\item (b)',r'\noindent\phantom{1.}\hspace{-1em}(b)'))
edit(90,(r'\frac{d\phi_j}{\dd x},',r'\frac{d\phi_i}{\dd x}'),(r'I(\phi_i)',r'l(\phi_i)'),('- F_j','- F_i'))
line(1002,lambda s:s.replace('ix^{j-1} - (i+1)x^j','ix^{i-1} - (i+1)x^i').replace('(x^j - x^{j+1})','(x^i - x^{i+1})',1).replace(r'\left[ [',r'\bigl[ [').replace(r'\right] \dd',r'\bigr] \dd').replace('- (x^i',r'\\&\qquad - (x^i'))
line(1003,lambda s:s.replace('x^j - x^{j+1}', 'x^i - x^{i+1}'))
for k,start,end,vals in [(1,1022,1051,'-0.1667 -0.0813 -0.1707 -0.0952 -0.1005 -0.0702'),(2,1081,1110,'1.1250 1.2950 -0.1511 1.2831 -0.1142 -0.0246')]:
 lines=raw.splitlines()[start-1:end]
 t=r'''\begin{table}[htbp]
\centering\small
\tabcap{2.5.%s}{Comparison of the Ritz and exact solutions of the equation}
%s
\par\renewcommand{\arraystretch}{1.12}
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}llccccc@{}}
\toprule
\multicolumn{2}{c}{Ritz coefficients$^\dagger$} & $x$ & \multicolumn{3}{c}{Ritz solution, $%s$} & \shortstack{Exact\\solution}\\
\cmidrule(lr){4-6}
&&& $N=1$ & $N=2$ & $N=3$ &\\
\midrule
'''%(k,lines[1],'-10u' if k==1 else 'u')
 coef=dict(zip([0,3,4,6,7,8],vals.split()))
 rows=[v for v in lines if re.search(r'0\.\d & |1\.0 & ',v)]
 assert len(rows)==11
 for j,v in enumerate(rows):
  t+=('$N=%d$'%(j//3+1) if j in [0,3,6] else '')+' & '+('$c_%d=%s$'%(j%3+1,coef[j]) if j in coef else '')+' & '+' & '.join(v.split(' & ')[-5:])+'\n'
 block(start,end,t+r'''\bottomrule
\end{tabular*}
\par\smallskip\raggedright\footnotesize
$^\dagger$The four-parameter Ritz solution coincides with the exact solution up to four decimal places.
\end{table}''')
for n in (1011,1017,1071,1239,1251):
 line(n,lambda s:re.sub(r'\\begin\{bmatrix\}([^&]*?)\\end\{bmatrix\}',r'\\begin{Bmatrix}\1\\end{Bmatrix}',s))
for i in [92,95]:edit(i,('[K][c]',r'[K]\{c\}'))
line(1054,lambda s:s.replace('U_3 &=','U_3 &=').replace(r'\phi_3 =',r'\phi_3 \\ &='))
line(1116,lambda s:s.replace(r'\[w(0)',r'\[\begin{gathered}w(0)').replace(r'\quad \left( EI',r'\\ \left( EI').replace(r'\tag',r'\end{gathered}\tag'))
edit(95,('with $c_j = 0$', 'with $c_f = 0$'),(r'$v = \phi_j$',r'$v = \phi_i$'))
line(1134,r'''\[EI\begin{bmatrix}4L&6L^2\\6L^2&12L^3\end{bmatrix}
\begin{Bmatrix}c_1\\c_2\end{Bmatrix}
=\frac{q_0L^3}{12}\begin{Bmatrix}4\\3L\end{Bmatrix}
+F_0L^2\begin{Bmatrix}1\\L\end{Bmatrix}
-M_0L\begin{Bmatrix}2\\3L\end{Bmatrix}\tag{2.5.27}\]''')
line(1140,r'''{\small\[\setlength{\arraycolsep}{3pt}
EI\begin{bmatrix}4&6L&8L^2\\6L&12L^2&18L^3\\8L^2&18L^2&\frac{144}{5}L^4\end{bmatrix}
\begin{Bmatrix}c_1\\c_2\\c_3\end{Bmatrix}
=\frac{q_0L^3}{60}\begin{Bmatrix}20\\15L\\12L^2\end{Bmatrix}
+F_0L^2\begin{Bmatrix}1\\L\\L^2\end{Bmatrix}
-M_0L\begin{Bmatrix}2\\3L\\4L^2\end{Bmatrix}\tag{2.5.29}\]}''')
edit(97,('Couble','double'),(r'\sin \ii',r'\sin i'),(r'\alpha_l \sin \alpha_i',r'\alpha_i \sin \alpha_i'),(r'\alpha_l^2 + \alpha_i^2',r'\alpha_i^2 + \alpha_j^2'),('(ij)(aj)','(ij)(ij)'))
edit(98,(r'\alpha_n^2 \cosh',r'\alpha_n^3 \cosh'),(r'\frac{1}{3}',r'\frac{1}{2}'))
edit(99,(r'\quad i = \sqrt',r'\quad \ii = \sqrt'))
line(1220,lambda s:s.replace(r'\left[ \sum',r'\left\{ \sum').replace(r'c_j \right]',r'c_j \right\}'))
edit(100,('_{L_1}^{L_2}','_{t_1}^{t_2}'),(r'(A - \lambda M)c = 0',r'(\mathbf A - \lambda \mathbf M)\mathbf c = \mathbf 0'))
line(1237,lambda s:s.replace(r'\[m_',r'\[\begin{gathered}m_').replace(r'\quad a_{11}',r'\\ a_{11}').replace(r'\]',r'\end{gathered}\]'))
edit(101,(r'\tilde{\lambda}',r'\bar{\lambda}'),(r'and $c_1$ [hence',r'and $c_i$ [hence'))
edit(89,(r'\noindent\phantom{1.}\hspace{-1em}(b)',r'\noindent(b)'))
edit(90,(r'we take $\phi_i = x(1',r'we take $\phi_1 = x(1'))
edit(94,(r'\phi_1 = x^3',r'\phi_1 = x^2'))
edit(102,('parameters $c_1$','parameters $c_i$'))
edit(103,('- I(\\delta u)',r'- l(\delta u)'),(r'k, \frac{\partial u}{\partial x}',r'k_x \frac{\partial u}{\partial x}'),(r'k, \frac{\partial u}{\partial y}',r'k_y \frac{\partial u}{\partial y}'))
edit(107,(r'+ \dd x^3',r'+ d x^3'))
block(1396,1422,lambda s:table('2.5.3',s.splitlines()[0].split('} ',1)[1],'ccccccc',r'$x$ & $u_{\text{exact}}$ & $U_R$ & $U_{PG}$ & $U_G$ & $U_{LS}$ & $U_C$','\n'.join(t.removesuffix(r'\\').strip() for t in s.splitlines()[3:] if t[:1].isdigit()),r'\small\setlength{\tabcolsep}{10pt}',r'\par\smallskip\raggedright\footnotesize '+s.splitlines()[-1]))
edit(108,(r'\frac{R}{R_c}',r'\frac{\partial R}{\partial c_i}'),('{6015}','{9935}'),('{1987}','{19870}'))
edit(109,('\\end{itemize}',''))
edit(110,('interelement boundaries.',r'interelement boundaries.'+'\n'+r'\end{itemize}'))
block(1467,1468,lambda s:s.split(r' \end{aligned}')[0].replace(r'+ v \left(',r'+ \nu \left(')+r'\\ \frac{\partial u}{\partial x}+\frac{\partial v}{\partial y}&=0\end{aligned}\right\}\quad\text{in }\Omega\tag{1}\]')
block(1472,1473,r'''\[\left.\begin{aligned}
\nu\left(\frac{\partial u}{\partial x}n_x+\frac{\partial u}{\partial y}n_y\right)-\frac1\rho Pn_x &=\hat t_x\\
\nu\left(\frac{\partial v}{\partial x}n_x+\frac{\partial v}{\partial y}n_y\right)-\frac1\rho Pn_y &=\hat t_y
\end{aligned}\right\}\quad\text{on }\Gamma_2\tag{3}\]''')
edit(111,(r'\quad (2)\]',r'\tag{2}\]'),(r'\phi_1 = x^t',r'\phi_i = x^i'),('-1, 0.333.385','-1{,}033.385'),('2, 667.261','2{,}667.261'))
edit(112,('2AEI','24EI'))
line(1529,r'''\emph{Answer:} (b) $c_{ij}=\frac{16}{\pi^4}\frac{1}{ij(i^2+j^2)}$, \quad $(i,j)$ odd, \quad $\phi_{ij}=\sin i\pi x\sin j\pi y$''')
edit(113,(r'\pi^2 i(i^2',r'\pi^3 i(i^2'),('E1 =','EI ='),('{a_0 L^2}{4a_0}','{q_0 L^2}{4a_0}'),('{a_0 L}{[2a_0]}','{q_0 L}{12a_0}'))
page(113,lambda s:re.sub(r'\\item \([123]\)',r'\\item',s.replace(r'\begin{enumerate}',r'\begin{enumerate}[label=(\arabic*)]')))
edit(114,(')e^{',r')\e^{'))
for i in range(110,115):
 page(i,lambda s:re.sub(r'(?m)^ *(?:\\textbf\{)?(2\.\d+)\}? ',r'\\problem{\1} ',re.sub(r'(?<!\{)Answer:',r'\\emph{Answer:}',s)))
edit(112,(r'\cos(\ii \pi',r'\cos(i\pi'),(r'$c_2 = 0$ for $i',r'$c_i = 0$ for $i'))
edit(113,(r'\phi_i = X^{(i+1)}',r'\phi_j = X^{(j+1)}'))
page(109,lambda s:s.rstrip()+'\n')
edit(108,('\\tag{2.5.73}\\]\n\\[R',r'\\ R'),(r'\[R\left(\frac{1}{3}\right) = 0:',r'\[\begin{gathered}R\left(\frac{1}{3}\right) = 0:'),(r'34c_2 = 18\]',r'34c_2 = 18\end{gathered}\tag{2.5.73}\]'))
for i in list(pages):
 if i>114:del pages[i]
from finalize import finish
finish()
