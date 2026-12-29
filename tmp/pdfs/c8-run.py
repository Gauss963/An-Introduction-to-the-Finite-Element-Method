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
line(470,lambda s:s.replace('Q_3^e','Q_2^e'))
move(444,r'\bookfig','element.}',443,'In general, the integral')
edit(444,('%\n\n','%\n'))
edit(445,('^c','^e'),(r'\Gamma_s',r'\Gamma_e'),('h_{33}','h_{23}'))
edit(446,('^c','^e'),(r'\Gamma_{rs}',r'\Gamma_e'),(r'\mathcal{Q}','Q'),('q_h','q_n'),('Q_{23}^e','Q_{33}^e'),('requirement $u_1^1','requirement $u_2^1'))
move(447,r'\bookfig','is assumed.}',446,'We illustrate the procedure')
edit(447,('%\n\n','%\n'),('h_{1,4}^1','h_{14}^2'),('h_{2,3}^1','h_{23}^1'),(r'\psi_1^1',r'\psi_1^2'))
edit(448,('h_{23}}','h_{23}^1}'),('q_1^1','q_n^1'))
for a in ['(Q_{22}^1 + Q_{14}^2)','(Q_{32}^1 + Q_{44}^2)']:edit(449,(a,r'\underline{'+a+'}'))
line(551,lambda s:vectors(s).replace('F_3^1 + F_2^2','F_3^1 + F_4^2'))
line(552,lambda s:s.replace('K_{14}^2','K_{11}^3').replace('[B]','$[B]$'))
line(590,lambda s:s.replace(r'\quad (8.2.70) \end{aligned}',r'\end{aligned}\tag{8.2.70}'))
line(551 if False else 570,lambda s:s.replace(r'u_j^e \beta_j',r'\frac{u_j^e\beta_j}{2A_e}').replace(r'u_j^e \gamma_j',r'\frac{u_j^e\gamma_j}{2A_e}').replace('aligned','gathered').replace('&=','=').replace(' & ',r' \quad '))
edit(452,('q_h','q_n'),(r'\psi_j^e$ for $w',r'\psi_i^e$ for $w'),(r'\Gamma_i',r'\Gamma_e'))
def psiij(s):
 a=s.split(r'\psi_j^e')
 assert len(a)==9
 return a[0]+''.join(r'\psi_'+k+'^e'+b for k,b in zip('ijijijii',a[1:]))
for n in [602,606]:
 s=raw.splitlines()[n-1].replace(r'\Gamma_i',r'\Gamma_e')
 edit(452,(s,psiij(s)))
edit(449,(r'\[\begin{bmatrix} K_{11}^1',r'{\renewcommand{\arraystretch}{1.45}\[\begin{bmatrix} K_{11}^1'),(r'\tag{8.2.64}\]',r'\tag{8.2.64}\]}'))
for n in (644,655,683,695,697):line(n,vectors)
edit(454,('[f^1]',r'\{f^1\}'))
edit(455,('^c','^e'))
line(661,lambda s:s.replace('K_{11}^3','K_{11}^4'))
block(662,663,r'''\[\begin{aligned}
 F_2&=(Q_2^1+Q_3^2+Q_1^3)+(f_2^1+f_3^2+f_1^3),\\
 F_3&=(Q_3^1+Q_2^2+Q_1^4)+(f_3^1+f_2^2+f_1^4)\\
 F_4&=F_2^3=Q_2^3+f_2^3,\\
 F_5&=(Q_1^2+Q_3^3+Q_2^4)+(f_1^2+f_3^3+f_2^4),\\
 F_6&=F_3^4=Q_3^4+f_3^4
\end{aligned}\]''')
def tall(s):return r'{\renewcommand{\arraystretch}{1.35}'+vectors(s)+'}'
line(667,lambda s:tall(s[:s.rindex(r'\begin{bmatrix}')]+r'''\begin{Bmatrix}
 Q_1^1\\ Q_2^1+Q_3^2+Q_1^3\\ Q_3^1+Q_2^2+Q_1^4\\ Q_2^3\\ Q_1^2+Q_3^3+Q_2^4\\ Q_3^4
\end{Bmatrix}\tag{8.3.8}\]'''))
line(671,lambda s:s.replace('Q_3^4','Q_1^3'))
block(673,674,r'''\[\begin{aligned}
 Q_2^1+Q_3^2+Q_1^3&=(Q_{21}^1+Q_{22}^1)+(Q_{32}^2+Q_{33}^2)+(Q_{11}^3+Q_{13}^3)\\
 &=Q_{21}^1+(Q_{22}^1+Q_{32}^2)+(Q_{33}^2+Q_{13}^3)+Q_{11}^3=0+0+0+0
\end{aligned}\]
where $Q_{21}^1$ and $Q_{11}^3$ are zero because of $q_n = 0$ and $Q_{22}^1 + Q_{32}^2$ and $Q_{33}^2 + Q_{13}^3$ are zero because of the balance of fluxes between neighboring elements.''')
line(679,tall(r'''\[\begin{bmatrix}
 K_{11}^1&K_{12}^1&K_{13}^1\\
 K_{21}^1&K_{22}^1+K_{33}^2+K_{11}^3&K_{23}^1+K_{32}^2\\
 K_{31}^1&K_{32}^1+K_{23}^2&K_{33}^1+K_{22}^2+K_{11}^4
\end{bmatrix}\begin{Bmatrix}U_1\\U_2\\U_3\end{Bmatrix}=
\begin{Bmatrix} f_1^1\\f_2^1+f_3^2+f_1^3\\ f_3^1+f_2^2+f_1^4\end{Bmatrix}\tag{8.3.11}\]'''))
edit(457,('^c','^e'))
line(701,lambda s:tall(s).replace('Q_{12}^3 + Q_{22}^2','Q_{32}^3 + Q_{22}^4'))
line(709,lambda s:vectors(s).replace('(f^e)',r'\{f^e\}'))
line(711,lambda s:s.replace('K_{23}U_5','K_{25}U_5'))
line(716,lambda s:s.replace('K_{35} = K_{13}','K_{55} = K_{33}').replace(r'\quad (8.3.19b)','').replace(r'\]',r'\tag{8.3.19b}\]'))
line(722,lambda s:vectors(s).replace(r'\[',r'\[\frac{1}{6}').replace(' = ',r' = \frac{1}{16}').replace(r'2 \\ 16 \\ 4',r'2 \\ 2 \\ 4'))
line(725,lambda s:s.replace('Q_3 = Q_1','Q_3 = Q_7').replace('Q_9 = Q_1^4','Q_9 = Q_3^4'))
line(726,tall)
line(730,vectors)
block(733,749,r'''\begin{table}[H]
\centering\tabcap{8.3.1}{Comparison of the finite element solutions $u(0,y)$ with the series solution and the Ritz solution of (8.3.1).}
\small\renewcommand{\arraystretch}{1.2}
\begin{tabular}{@{}ccccccc@{}}
\toprule
 &\multicolumn{2}{c}{Triangular elem.}&\multicolumn{2}{c}{Rectangular elem.}& Ritz & Series\\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}
$y$ & Mesh T1 & Mesh T2 & Mesh R1 & Mesh R2 & \shortstack{solution\\(2.5.39)} & \shortstack{solution\\(2.5.40)}\\
\midrule
0.00 & 0.3125 & 0.3013 & 0.3107 & 0.2984 & 0.3125 & 0.2947\\
0.25 & $0.2708^{1}$ & 0.2805 & $0.2759^{1}$ & 0.2824 & 0.2930 & 0.2789\\
0.50 & 0.2292 & 0.2292 & 0.2411 & 0.2322 & 0.2344 & 0.2293\\
0.75 & $0.1146^{1}$ & 0.1393 & $0.1205^{1}$ & 0.1414 & 0.1367 & 0.1397\\
1.00 & 0.0000 & 0.0000 & 0.0000 & 0.0000 & 0.0000 & 0.0000\\
\bottomrule
\multicolumn{7}{@{}l}{\footnotesize\textsuperscript{1}Interpolated values}
\end{tabular}
\end{table}''')
edit(460,('q_i, q_j','q_x, q_y'))
line(758,lambda s:s.replace('q_x','q_y',1).replace('u_x','u_h'))
line(763,lambda s:s.replace('4yU_3','4yU_5').replace('q_y','q_x'))
line(764,lambda s:s.replace('4xU_3','4xU_5').replace('q_x','q_y'))
edit(461,(r'u_y^\epsilon(x)',r'u_h^\epsilon(s)'),(r'u_x^\epsilon',r'u_h^\epsilon'),(r'^\epsilon','^e'))
edit(462,('^c','^e'))
move(462,r'\bookfig{8.3.6}','elements.}',461,'For quadratic elements')
move(462,r'\bookfig{8.3.5}','(x, 0)$.}',461,r'\bookfig{8.3.6}')
move(464,r'\bookfig{8.4.1}','domain.}',463,'A second consideration')
edit(464,('%\n\n','%\n'))
edit(462,('%\n\n','%\n'))
def meshtable(a,b,num,cap,h,r,n):
 rawls=raw.splitlines()
 rows='\n'.join(x[:-2].rstrip() for x in rawls[r-1:b] if x.endswith(r'\\'))
 t=table('8.4.'+str(num),cap,'c'*n,h,rows,r'\small\setlength{\tabcolsep}{'+('11pt' if n==5 else '7pt')+'}',r'\par\smallskip\footnotesize $\dagger$See Fig.~8.4.'+str(num+1)+' for the finite element meshes.',placement='H')
 block(a,b,t)
meshtable(837,851,1,r'Comparison of the finite element solutions obtained using various linear triangular-element meshes$^\dagger$ with the series solution of the problem in Example~8.3.1.',r''' &\multicolumn{3}{c}{Finite element solution}&\\
\cmidrule(lr){2-4}
Node & Mesh 1 & Mesh 2 & Mesh 3 & Series solution''',842,5)
meshtable(860,896,2,r'Convergence of the finite element solution (with mesh refinement)$^\dagger$ of the problem in Example~8.3.1.',r'''\multicolumn{2}{c}{Location}&\multicolumn{4}{c}{Finite element solution}&\\
\cmidrule(lr){1-2}\cmidrule(lr){3-6}
$x$ & $y$ & $2\times2$ & $4\times4$ & $6\times6$ & $8\times8$ & Series solution''',865,7)
edit(468,('load-representation',r'load-repre\-sen\-ta\-tion'))
line(919,lambda s:s.replace(r' \tag{8.5.1}',''))
line(920,lambda s:s.replace(r'\]',r'\tag{8.5.1}\]'))
def joinpair(a,b,num):
 def combine(s):
  s=s.replace(r'\tag{'+num+'}','').replace('\\]\n\\[',r' \\ ' )
  return r'\[\begin{aligned} '+s[2:-2].replace(' = ',' &= ')+r'\end{aligned}\tag{'+num+r'}\]'
 block(a,b,combine)
joinpair(951,952,'8.5.7')
def splitmatrix(s):
 return r'{\setlength{\arraycolsep}{3.4pt}\[\begin{aligned} '+s[2:].replace(' = ',' &= ').replace(r'\\ + ',r'\\[4pt] &\quad + ').replace(r'\tag',r'\end{aligned}\tag')+'}'
for n in (968,973):line(n,splitmatrix)
for n in (966,969,977):line(n,vectors)
edit(472,(r'1 \\ 0 \\ 0 \\ 1 \\ 1 \\ 4',r'1 \\ 0 \\ 0 \\ 0 \\ 1 \\ 4'))
edit(471,('h_{i2}','h_{12}'))
edit(475,(r'q_n \psi_i \dd x',r'q_n \psi_i \dd s'))
line(1035,lambda s:s.replace('K_{13} = K_{32}','K_{15} = K_{32}'))
line(1036,lambda s:s.split('F_6')[0]+r'F_6 = Q_3^1 + Q_1^2 + Q_2^4 + Q_2^7 + Q_1^9 + Q_3^{10}, \quad \text{etc.}\]')
edit(476,('K^c','K^e'),('F_3 = F_3','F_3 = F_5'),('U_4, & U_6','U_5, & U_6'))
block(1045,1046,r'''{\small\[\begin{gathered}
 K_{11}U_1+K_{12}U_2+\cdots+K_{1(12)}U_{12}=F_1=(Q_1^1+Q_3^2)=0\\
 K_{21}U_1+K_{22}U_2+\cdots+K_{2(12)}U_{12}=F_2=(Q_2^1+Q_1^3+Q_3^4)=0\\
 \vdots\\
 K_{71}U_1+K_{72}U_2+\cdots+K_{7(12)}U_{12}=F_7=(Q_3^3+Q_1^4+Q_2^6+Q_2^9+Q_1^{11}+Q_3^{12})=0
\end{gathered}\tag{8.5.20}\]}''')
line(1052,vectors)
edit(477,('K_{41(2)}','K_{4(12)}'),('K_{jj}','K_{IJ}'))
edit(478,('K^c','K^e'),('[f^c]','[f^e]'),('Q_3^3','Q_2^3'))
line(1072,lambda s:vectors(s.replace(r'\[',r'\[\frac{k}{6}').replace(' k & 0 &',' 0 &').replace(' 6 & -1',' -1').replace('16 & -2 & -2','16 & -2')))
def numtable(a,b,k,head,rows,fmt='ccccccc',opts=r'\small\setlength{\tabcolsep}{7pt}'):
 ls=raw.splitlines()
 caption=ls[a-1].split('} ',1)[1].replace(r'\textsuperscript{†}',r'$^\dagger$')
 data='\n'.join(t.removesuffix(r' \\') for t in ls[rows-1:b-1] if ' & ' in t)
 foot=r'\par\smallskip\footnotesize '+ls[b-1].replace(r'\textsuperscript{†}',r'$\dagger$') if 'superscript' in ls[b-1] else ''
 block(a,b,table(k,caption,fmt,head,data,opts,foot,placement='htbp'))
numtable(1073,1103,'8.5.1',r'''&&\multicolumn{2}{c}{Triangles}&\multicolumn{2}{c}{Rectangles}&\\
\cmidrule(lr){3-4}\cmidrule(lr){5-6}
$x$ & $y$ & $3\times2$ & $6\times4$ & $3\times2$ & $6\times4$ & Analytical solution''',1078)
edit(479,('Q_2^1','Q_2^3'))
edit(475,(r'\topic{Triangular Element Mesh (12 Elements)}',r'\topic{\emph{Triangular Element Mesh (12 Elements)}}'))
edit(476,('aligned} U_1, &',r'array}{cccccc} U_1, &'),(r'F_{12} \end{aligned}',r'F_{12} \end{array}'))
edit(478,(r'\begin{table}[htbp]',r'\begin{table}[H]'))
line(1124,lambda s:s.replace('k_i','k_x').replace(r'} \frac{\partial \psi_i}',r'} \frac{\partial \psi_j}'))
line(1128,lambda s:r'{\setlength{\arraycolsep}{3.7pt}'+vectors(s).replace(' [K',' {}[K').replace(' [H',' {}[H')+'}')
edit(480,('[T^e]',r'\{T^e\}'),('|f^e| = |0|',r'\{f^e\} = \{0\}'),(r'b / \frac',r'b \Big/ \frac'))
line(1142,lambda s:s.replace('H_{33}^8','H_{33}^4').replace(r' + K_{24}^8 U_{14} \\',r' \\ {}+ K_{24}^8 U_{14}'))
line(1143,r'\topic{Node 14 (for Heat $Q_{14}$)}')
line(1144,lambda s:s.replace(r'\[Q',r'\[\begin{aligned} Q').replace(r'Q_3^2','Q_3^7').replace('= K','&= K').replace('+ K_{34}',r'\\ &\quad + K_{34}').replace('K_{35}','K_{43}').replace(r'\]',r'\end{aligned}\]'))
line(1145,lambda s:s.replace('^*','^e'))
line(1146,lambda s:s.replace(r'k_i \mu',r'k_x \mu').replace('k_i','k_y'))
line(1168,lambda s:s.replace('K_{13}','K_{33}').replace('H_{32}','H_{22}'))
line(1172,lambda s:s.replace('Q_3^4','Q_2^4',1).replace(r'\psi_3^4',r'\psi_2^4'))
line(1174,lambda s:s.replace('_3^4','_5^4'))
line(1176,lambda s:s.replace('u_1','u_3').replace(r'\psi_1',r'\psi_3').replace('U_3','U_5'))
block(1160,1162,lambda s:r'\begin{enumerate}[label=(\alph*)]'+'\n'+re.sub(r' *\([abc]\)',r'\\item',s)+'\n'+r'\end{enumerate}')
edit(483,(r'\quad (8.5.35\dd )',r'\tag{8.5.35d}'))
line(1180,lambda s:s[:-2]+r'\tag{8.5.33}\]')
line(1229,r'\[a_{11}\frac{\partial\phi}{\partial x}n_x+a_{22}\frac{\partial\phi}{\partial y}n_y=\phi_n\quad\text{on }\Gamma_2\tag{8.5.45}\]')
line(1232,r'\emph{Essential}')
move(485,r'\bookfig{8.5.5}',r'Example 8.5.4.}',485,'A mesh of 64')
pages[485]+=r'''\[\begin{aligned}
\text{node 25:} &\quad \int_0^h (0.24)\psi_1^1\dd s\\
\text{node 24:} &\quad \int_0^h (0.24)\psi_2^1\dd s +\int_0^h (0.24)\psi_1^2\dd s
\end{aligned}\]
'''
edit(486,(r'\psi_i^*(s)',r'\psi_1^e(s)'),('^*','^e'),('F_{23} = q_0','F_{25} = q_0'))
edit(487,('^*','^e'),(r'\Omega_i',r'\Omega_e'),('F_{38}','F_{28}'))
edit(488,(r'\frac{v_x}{v_y}',r'\frac{v_y}{v_x}'),('$+v_x$ axis','+ve $x$ axis'))
move(489,r'\bookfig{8.5.8}',r'(Example 8.5.5).}',489,r'\topic{Stream Function')
move(490,r'\bookfig{8.5.9}',r'8.5.8).}',490,'In selecting a mesh')
edit(490,(r'\int_0^x',r'\int_0^y'),('U_{41} = U_{47}','U_{31} = U_{37}'))
edit(491,(r'\topic{Velocity Potential Formulation (PF)}',r'\topic{\emph{Velocity Potential Formulation (PF)}}'))
numtable(1348,1378,'8.5.2',r'''&&\multicolumn{2}{c}{Stream function}&\multicolumn{2}{c}{Velocity $v_x=\partial\psi/\partial y$}&\multicolumn{2}{c}{Velocity $v_x=-\partial\phi/\partial x$}\\
\cmidrule(lr){3-4}\cmidrule(lr){5-6}\cmidrule(lr){7-8}
$x$ & $y$ & Mesh T1 & Mesh Q1 & Mesh T1 & Mesh Q1 & Mesh T1 & Mesh Q1''',1353,'cccccccc',r'\footnotesize\setlength{\tabcolsep}{4pt}')
edit(492,(r'\textsuperscript{†}',r'$^\dagger$'),(r'\Gamma_x',r'\Gamma_e'),('velocity $v_y$','velocity $v_t$'),('v_y(\\theta)','v_t(\\theta)'))
line(1391,r'\[\theta=\tan^{-1}\left(\frac{y}{4-x}\right),\quad r=\sqrt{(4-x)^2+y^2},\quad v_t=v_x\sin\theta+v_y\cos\theta\tag{8.5.50b}\]')
edit(494,('v_i','v_t'))
edit(489,(r'\topic{Stream Function Formulation}',r'\topic{\emph{Stream Function Formulation}}'))
move(495,r'\bookfig{8.5.14}',r'domain of analysis.}',495,'Consider a cylindrical bar')
line(1446,r'\[[K^e]\{u^e\}=\{f^e\}+\{Q^e\}\tag{8.5.61a}\]')
numtable(1456,1484,'8.5.3',r'''&&\multicolumn{3}{c}{Linear elements}&\multicolumn{3}{c}{Quadratic elements$^\dagger$}\\
\cmidrule(lr){3-5}\cmidrule(lr){6-8}
$x$ & $y$ & $2\times2$ & $4\times4$ & $8\times8$ & $1\times1$ & $2\times2$ & $4\times4$''',1461,'cccccccc',r'\small\setlength{\tabcolsep}{5pt}')
for n in [1488,1489]:line(n,lambda s:s.replace('(2n+1)^3','(2n+1)^2'))
numtable(1490,1522,'8.5.4',r'''&&\multicolumn{3}{c}{Mesh}&\\
\cmidrule(lr){3-5}
$x$ & $y$ & $2\times2$ & $4\times4$ & $8\times8$ & Analytical solution''',1495,'cccccc')
edit(498,(r' &  \\',r' \\'),(r'\sigma_{xz}(x, y) [= -\sigma_{xz}',r'\bar{\sigma}_{yz}(x, y) [= -\bar{\sigma}_{xz}'))
edit(499,(r'\vec{\sigma}',r'\bar{\sigma}'),(r'\bar{\sigma}_x ',r'\bar{\sigma}_{xz} '),(r'\bar{\sigma}_y ',r'\bar{\sigma}_{yz} '))
line(1558,lambda s:s.replace(r'x} +',r'x} n_x +').replace(r'y}\tag',r'y} n_y\tag'))
line(1575,lambda s:s.replace(r'\{u^e\}',r'\{\dot u^e\}',1))
line(1585,r'\[([K]-\lambda[M])\{U\}=\{0\}\tag{8.6.8}\]')
line(1587,r'\[\left|[K]-\lambda[M]\right|=0\]')
edit(502,('a_{01}','a_0'))
for i in (500,502):edit(i,(r' e^{-\lambda',r' \e^{-\lambda'))
edit(503,(r'\hat{u}',r'\dot{u}'),('Q_j^s','Q_j^e'),('Crank-Nicolson','Crank--Nicolson'))
for n in [1624,1634]:line(n,lambda s:vectors(s).replace('^*','^1'))
edit(504,('Q_1^*','Q_1^1'),('^*','^e'))
numtable(1637,1655,'8.6.1',r'''&\multicolumn{4}{c}{Triangles}&\multicolumn{4}{c}{Rectangles}&Analytical\\
\cmidrule(lr){2-5}\cmidrule(lr){6-9}
$\lambda$ & $1\times1$ & $2\times2$ & $4\times4$ & $8\times8$ & $1\times1$ & $2\times2$ & $4\times4$ & $8\times8$ & solution$^\dagger$''',1642,'c'*10,r'\footnotesize\setlength{\tabcolsep}{3pt}')
edit(505,(r'\lambda_3(\lambda_{11}',r'\lambda_3(\lambda_{31}'),(r'\lambda_4(\lambda_{13})$ & --- & 76',r'\lambda_4(\lambda_{33})$ & --- & 76'),(r'\lambda_4(\lambda_{13}',r'\lambda_4(\lambda_{15}'),(r'\end{tabular}',r'\end{tabular}\par\smallskip\footnotesize $\dagger$'+raw.splitlines()[1654].replace(' n^2 (',r' \pi^2 (')))
page(495,lambda s:re.sub(r'%\n+mechanics','%\nmechanics',s))
edit(506,('M^c','M^e'),('K^c','K^e'),('[f^c]',r'\{f^e\}'))
edit(507,('Crank-Nicolson','Crank--Nicolson'))
numtable(1695,1729,'8.6.2',r'''&Exact&FDM&&FEM&&(FEM)\\
Node & (steady) & (steady) & Error & (steady) & Error & at $t=1.0^\dagger$''',1698)
page(508,lambda s:s.replace(r'\end{tabular}',r'\end{tabular}\par\smallskip\footnotesize $\dagger$'+raw.splitlines()[1728].replace('Crank-Nicolson','Crank--Nicolson'),1))
numtable(1731,1769,'8.6.3',r'''Time &&\multicolumn{4}{c}{Temperature along the line $y=0$: $T(x,0,t)\times10$}\\
\cmidrule(lr){3-6}
$t$ & Element$^\dagger$ & $x=0.0$ & $x=0.25$ & $x=0.5$ & $x=0.75$''',1736,'cccccc',opts=r'\small\setlength{\tabcolsep}{10pt}')
page(508,lambda s:re.sub(r'\n([RT]\d &)',r'\n & \1',s))
edit(509,(r'[\ddot{u}^e]',r'\{\ddot{u}^e\}'),('[u^e]',r'\{u^e\}'),('($i =',r'($\ii ='))
numtable(1813,1835,'8.6.4',r'''&\multicolumn{3}{c}{Triangular (linear)}&\multicolumn{3}{c}{Rectangular (linear)}&\\
\cmidrule(lr){2-4}\cmidrule(lr){5-7}
$\omega_{mn}$ & $2\times 2$ & $4\times 4$ & $8\times 8$ & $2\times 2$ & $4\times 4$ & $8\times 8$ & Analytical''',1818,'c'*8,r'\small\setlength{\tabcolsep}{5pt}')
edit(511,(' &  &  & ',' & '),(r'\omega_{22}$ & --- & 13',r'\omega_{32}$ & --- & 13'))
line(1842,r'''\[\begin{aligned}
 \{u\}_{s+1} &= \{u\}_s + \Delta t \{\dot{u}\}_s + \frac{(\Delta t)^2}{2} \{\ddot{u}\}_{s+\gamma} \\
 \{\dot{u}\}_{s+1} &= \{\dot{u}\}_s + \Delta t \{\ddot{u}\}_{s+\alpha} \\
 \{\ddot{u}\}_{s+\theta} &= (1 - \theta) \{\ddot{u}\}_s + \theta \{\ddot{u}\}_{s+1} \end{aligned}\tag{8.6.18a}\]''')
block(1845,1851,r'''\[\begin{aligned}
 \alpha=\tfrac12,\ \gamma=\tfrac12:\quad &\text{constant-average acceleration method (stable scheme)}\\
 \alpha=\tfrac12,\ \gamma=\tfrac13:\quad &\text{linear acceleration method (conditionally stable)}\\
 \alpha=\tfrac12,\ \gamma=0:\quad &\text{central difference method (conditionally stable)}
\end{aligned}\tag{8.6.18b}\]''')
edit(512,(r'a_4\{\ddot',r'a_4\{\dot'),(r'a_3\{u\}_{s+1} - \{u\}_s',r'a_3(\{u\}_{s+1} - \{u\}_s)'),(r'\{\ddot{u}\}_{s+1} = \{\ddot',r'\{\dot{u}\}_{s+1} = \{\dot'),(r'\{\ddot{u}\}_0$ for each',r'\{\dot{u}\}_0$ for each'),('velocity is $u_0','velocity is $v_0'))
edit(513,(r'values of $\bar{u}',r'values of $\ddot{u}'),(r'\gamma = \frac{1}{3}$, there',r'\gamma = \frac{1}{2}$, there'))
edit(509,(r'\subsection{Hyperbolic',r'\clearpage'+'\n'+r'\subsection{Hyperbolic'))
edit(514,(r'\section{Summary}',r'\clearpage'+'\n'+r'\section{Summary}'))
edit(515,('Answer:',r'\emph{Answer:}'))
edit(516,(r'vector $\hat',r'vector $4\hat'))
edit(517,(r'd\psi_j',r'\dd \psi_j'))
def problems(a,b):
 for i in range(a,b+1):
  page(i,lambda s:re.sub(r'(?m)^(?:\\textbf\{)?(8\.\d+(?:--8\.\d+)?)\}? ',r'\\problem{\1} ',s))
  page(i,lambda s:re.sub(r'(?m)^(?:\\textbf\{)?Figure (P8\.\d+)\}?$',r'\\bookfig{\1}{}',s))
problems(515,518)
edit(519,('    (b)','\n(b)'),(r'\textbf{Answer:',r'\emph{Answer:'))
edit(520,(r'\pi x}{(2n',r'\pi x\,\sinh(2n+1)\pi y}{(2n'),('U_3 = 0.625','U_5 = 0.625'),('Answer:',r'\emph{Answer:}'))
problems(519,520)
def duo(i,k,l):
 a=r'\bookfig{P8.'+str(k)+'}{}'
 b=r'\bookfig{P8.'+str(l)+'}{}'
 assert a+'\n\n'+b in pages[i]
 edit(i,(a+'\n\n'+b,r'''\begin{figure}[htbp]\centering
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P8.%s}\figcap{P8.%s}{}\end{minipage}\hfill
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P8.%s}\figcap{P8.%s}{}\end{minipage}
\end{figure}'''%(k,k,l,l)))
block(2039,2044,'')
edit(521,('Answer:',r'\emph{Answer:}'),(r'\text{constant line}',r'\text{constant}$ line'.removesuffix('$ line')))
edit(521,('constant}$. Hence','constant}$ line. Hence'))
problems(521,522)
duo(521,24,25)
problems(523,524)
problems(525,525)
problems(526,528)
edit(530,(r'\lambda_{max}',r'\lambda_{\max}'))
edit(531,(r'\textbf{8.57 (Space-time element)}',r'\problem{8.57} \emph{(Space-time element)}'),(r'\textbf{8.58 (Space-time finite element)}',r'\problem{8.58} \emph{(Space-time finite element)}'),(r'^\epsilon','^e'),(r'x_\alpha','x_a'),('x=x_0','x=x_a'))
line(2195,lambda s:s.replace(r'\{i\}',r'\{\ddot u\}'))
line(2196,lambda s:s.replace(r'\{i\}',r'\{\dot u\}',2).replace(r'\{i\}',r'\{\ddot u\}'))
line(2197,lambda s:s.replace(r'\{i\}',r'\{\dot u\}',1).replace(r'\{i\}',r'\{\ddot u\}'))
edit(532,(r'\gamma = \frac{1}{3}',r'\gamma = \frac{1}{2}'),(r'[\ddot{u}]',r'\{\ddot{u}\}'),(r'[\dot{u}]',r'\{\dot{u}\}'),('[u]',r'\{u\}'),('625-631','625--631'))
block(2216,2217,r'''\[\begin{aligned}
0 &= \sum_{j=1}^n M_{ij}^{11} \dot{U}_j + \sum_{j=1}^n K_{ij}^{11} U_j + \sum_{j=1}^n K_{ij}^{12} V_j - F_i^1 \\
0 &= \sum_{j=1}^n M_{ij}^{22} \dot{V}_j + \sum_{j=1}^n K_{ij}^{21} U_j + \sum_{j=1}^n K_{ij}^{22} V_j - F_i^2
\end{aligned}\tag{iv}\]''')
page(532,lambda s:re.sub(r'\\quad \((i{1,3})\)\\\]',r'\\tag{\1}\\]',s))
edit(533,(r'\begin{enumerate}',r'\begin{enumerate}[start=6]'))
problems(529,532)
edit(532,(r'\backsection{References',r'\clearpage\backsection{References'))
for i in range(525,531):
 page(i,lambda s:re.sub(r'\\bookfig\{(P8\.\d+)\}\{\}',r'\\begin{figure}[H]\\centering\\input{figures/fig-\1}\\figcap{\1}{}\\end{figure}',s))
for i in list(pages):
 if i>533:del pages[i]
from finalize import finish
finish()
