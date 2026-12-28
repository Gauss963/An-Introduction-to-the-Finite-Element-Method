from base import *
for i in [168,170]:page(i,vectors)
edit(168,('^c','^e'))
edit(169,(r'\quad (4.2.4a)',''),(r'\end{aligned}',r'\end{aligned}\tag{4.2.4a}'))
edit(170,('F_4 = F_2^{(2)}','F_3 = F_2^{(2)}'),('F_4 = F_3^{(3)}','F_4 = F_2^{(3)}'))
line(65,lambda s:vectors(s).replace(r'\left\{ \theta_1^e \right\}',r'\begin{Bmatrix}\theta_1^e\\\theta_2^e\end{Bmatrix}'))
for n in (78,98,107):line(n,vectors)
line(93,r'''{\small\setlength{\arraycolsep}{2.3pt}
\[\begin{aligned}
[K]&=\left[\begin{array}{cccccc}
\overset{\scriptstyle1}{K_{11}^1}&\overset{\scriptstyle2}{K_{12}^1}&\overset{\scriptstyle3}0&\overset{\scriptstyle4}0&\overset{\scriptstyle5}0&\overset{\scriptstyle6}0\\
 &K_{22}^1+K_{22}^2+K_{22}^5&K_{21}^2&0&K_{21}^5&0\\
 &&K_{11}^2+K_{22}^3&K_{21}^3&0&0\\
 &&&K_{11}^3+K_{11}^4&K_{12}^4&0\\
 \text{symm.}&&&&K_{22}^4+K_{11}^5+K_{11}^6&K_{12}^6\\
 &&&&&K_{22}^6
\end{array}\right]\begin{array}{c}\vphantom{\overset{1}{K_{11}^1}}1\\2\\3\\4\\5\\6\end{array}\\[6pt]
&=\begin{bmatrix}
0.2&-0.2&0&0&0&0\\
&0.2+0.1+0.1&-0.1&0&-0.1&0\\
&&0.1+0.2&-0.2&0&0\\
&&&0.2+0.0667&-0.0667&0\\
\text{symm.}&&&&0.0667+0.1+0.05&-0.05\\
&&&&&0.05
\end{bmatrix}
\end{aligned}\tag{4.2.12}\]}''')
edit(173,('V_1 = 153.85','V_3 = 153.85'),('0.05V_3','0.05V_5'))
edit(174,(r'2r}{\dd }','2r}{d}'),(r'\pi \dd ^4',r'\pi d^4'),('d_e^4}{128\\mu h_e} (P_1','d^4}{128\\mu h_e} (P_1'))
move(174,r'\bookfig{4.2.5}','pipes.}',174,'Equation (4.2.13b)')
page(174,lambda s:re.sub(r'%\n+flow','%\nflow',s))
edit(172,(r'\setlength{\arraycolsep}{2.3pt}',r'\setlength{\arraycolsep}{2.3pt}\renewcommand{\arraystretch}{1.32}'))
block(164,170,lambda s:r'\begin{center}\renewcommand{\arraystretch}{1.12}'+s.replace('cccc',r'cl@{\qquad}cl').replace('\n\n','\n')+r'\end{center}')
edit(176,('[T^e]',r'\{T^e\}'))
for i in (178,179,180):page(i,vectors)
edit(178,('R_{ih}','R_{th}'))
edit(179,('Q_2^1 + Q_1^1','Q_2^1 + Q_1^2'),('Q_2^2 + Q_1^1','Q_2^2 + Q_1^3'),('Q_3^1','Q_2^3'))
def smaller(s):return r'{\small\setlength{\arraycolsep}{3pt}'+s+'}'
line(262,lambda s:vectors(s.replace('[f]',r'\{f\}')))
line(264,lambda s:smaller(s.replace(r'\begin{pmatrix} kA \\ h \end{pmatrix}',r'\left(\frac{kA}{h}').replace(r'\begin{pmatrix}',r'\right)\begin{Bmatrix}').replace('pmatrix','Bmatrix')))
def nodals(q):
 return r'\begin{Bmatrix} Q_1^1 \\ Q_2^1 + Q_1^2 \\ Q_2^2 + Q_1^3 \\ Q_2^3 + Q_1^4 \\ Q_2^4 \end{Bmatrix}'.replace('Q',q)
line(265,r'\[='+nodals('Q')+'+'+nodals('f')+r'\]')
line(269,r'\[U_1=T_0,\;Q_2^1+Q_1^2=0,\; Q_2^2+Q_1^3=0,\;Q_2^3+Q_1^4=0,\;Q_2^4=-\beta A U_5+\beta A T_\infty\]')
block(274,279,lambda s:smaller(vectors(s.replace('Q_3^4','Q_2^4').replace('aligned','gathered'))))
line(283,r'\[k=385\ \mathrm{W(m\cdot{}^\circ C)},\quad \beta=25\ \mathrm{W(m^2\cdot{}^\circ C)},\quad T_0=100^\circ\mathrm C,\quad T_\infty=20^\circ\mathrm C\]')
line(287,lambda s:s.replace(r', \quad',r'\]\['))
block(290,293,lambda s:r'{\footnotesize\setlength{\arraycolsep}{2.4pt}'+vectors(s.replace('aligned','gathered'))+'}')
line(301,lambda s:smaller(s.replace('x_e}^{x_0','x_a}^{x_b')))
line(310,lambda s:smaller(s.replace(r'\left( \begin{array}{ccccc}',r'\begin{bmatrix}').replace(r'\end{array} \right)',r'\end{bmatrix}',2).replace(r'\[',r'\[\left(\frac{kA}{3h}').replace(r'\left( \begin{array}{c}',r'\right)\begin{Bmatrix}').replace(r'\end{array} \right)',r'\end{Bmatrix}')))
line(311,lambda s:s.replace(r'Q_1^2 \\ Q_2^2',r'Q_2^1 \\ Q_3^1+Q_1^2 \\ Q_2^2'))
line(315,r'\[U_1=T_0,\quad Q_2^1=0,\quad Q_3^1+Q_1^2=0,\quad Q_2^2=0,\quad Q_3^2=-\beta A U_5+\beta A T_\infty\]')
line(317,lambda s:smaller(vectors(s)))
line(318,lambda s:vectors(s.replace('7kA}{30','7kA}{3h')))
line(326,lambda s:smaller(s.replace(r'{T_\infty}^{T_0}','{x_a}^{x_b}').replace(' = 1.62756',r'\\ &= 1.62756')))
edit(184,('4.3,19','4.3.19'),('Q_1^1 + Q_1^2','Q_2^1 + Q_1^2'),(r'U_5 = T_\infty','U_5 = T_L'),('Q_2^1 = -0.075','Q_2^4 = -0.075'))
edit(185,(r'50 \text{ W/(m}^2\text{}',r'50 \text{ W/(m}'))
edit(186,(r'\theta_{i-1} - 2',r'\theta_{i+1} - 2'),(r'\theta_2 - \theta_1 = \theta_1',r'\theta_2 - \theta_3 = \theta_1'))
edit(187,(r'\theta_2 \\ \theta_1',r'\theta_2 \\ \theta_3'))
for i in [187,188]:page(i,vectors)
edit(188,('^*','^e'))
page(188,lambda s:re.sub('where .*?and .*?\\$\\.',lambda m:r'where $\theta_1^1=U_1$, $\theta_2^1=U_2=\theta_1^2$, and $\theta_2^2=U_3$.' if 'theta_1^e' in m[0] else m[0],s))
page(188,lambda s:re.sub(r'\\\[.*?\\tag\{4\.3\.31\}\\\]',lambda m:smaller(m[0]),s))
def rows(a,b):
 return [x.removesuffix(r'\\').strip() for x in raw.splitlines()[a-1:b] if '&' in x]
block(425,444,table('4.3.1',raw.splitlines()[424].split('} ',1)[1].replace('0,05','0.05'),'cccccc',r'''& Exact & \multicolumn{2}{c}{FEM$^\dagger$ solution} & \multicolumn{2}{c}{FDM solution}\\
\cmidrule(lr){3-4}\cmidrule(lr){5-6}
$x$ & solution & $N=2$ & $N=4$ & $N=2$ & $N=4$''','\n'.join(rows(430,438)).replace('*',r'\rlap{$^*$}'),r'\setlength{\tabcolsep}{11pt}',r'''
\par\smallskip\begin{minipage}{.91\linewidth}\footnotesize
$^*$Values computed by interpolation.\\
$^\dagger$FEM, finite element method; FDM, finite difference method.
\end{minipage}'''))
edit(189,('kdT',r'k\dd T'),('[T^e]',r'\{T^e\}'),('Q_i^e','Q_1^e'),('Q_j^e','Q_2^e'))
edit(190,('h_r','h_e'),('r_r','r_e'),('Q_1^1 = \\pi k','Q_2^1 = \\pi k'),(r'Q_2^1 \\ Q_3^1',r'Q_2^1 + Q_1^2 \\ Q_2^2'),('Q_3^1 + Q_1^1','Q_2^1 + Q_1^2'),('Q_3^2','Q_2^2'))
page(190,vectors)
line(486,lambda s:smaller(s.replace('T_h(r) =',r'\begin{aligned}T_h(r) &=').replace(r' \\ = \begin{cases}',r' \end{cases}\\ &= \begin{cases}').replace(r'\]',r'\end{aligned}\]')))
edit(191,('of $Q(r) =',r'of $\bar Q(r) ='))
def radial():
 results=[]
 for i,l in enumerate(rows(499,515)):
  v=l.split(' & ')
  for j in range(1,5):
   if i%(2**(4-j))==0:v[j]=r'\underline{'+v[j]+'}'
  results.append(' & '.join(v))
 return table('4.3.2',raw.splitlines()[493].split('} ',1)[1].replace('10^6','10^8').replace('superscript{2}','superscript{3}'),'cccccc',r'''\multicolumn{6}{c}{Temperature $T(r)^\dagger$}\\
\midrule
& One & Two & Four & Eight &\\
$r/R_0$ & element & elements & elements & elements & Exact''','\n'.join(results),r'\setlength{\tabcolsep}{9pt}',r'\par\smallskip{\footnotesize $^\dagger$ The underlined terms are nodal values and others are interpolated values.}')
block(494,518,radial())
edit(189,(r'\{T^e\}','[T^e]'))
edit(186,(r'\theta_{i+1} - 2',r'\theta_{i-1} - 2'))
line(551,r'\[[\bm K^e]\{\bm u^e\} = \{\bm f^e\} + \{\bm Q^e\} \quad \text{or} \quad \bm K^e \bm u^e = \bm f^e + \bm Q^e\tag{4.4.4a}\]')
line(553,lambda s:s.replace('^c','^e').replace('{y_0}^{y_0}','{y_a}^{y_b}').replace('_{u_0}','_a'))
for n in [561,578]:line(n,vectors)
block(564,569,r'''{\small\[\begin{aligned}
\textbf{Set 1:}\quad &u(-L)=0,\quad u(L)=0 &&\text{(two stationary walls)}\\
\textbf{Set 2:}\quad &u(-L)=0,\quad u(L)=U_0 &&\text{(bottom wall stationary and top wall moving)}
\end{aligned}\tag{4.4.5}\]}''')
line(574,lambda s:s.replace(r'\frac{f_0 L^2 y}{2\mu L}',r'\frac{f_0 L^2}{2\mu}\frac yL'))
line(526,r'\clearpage'+'\n'+raw.splitlines()[525])
edit(196,('^c','^e'),('A_c','A_e'),('pmatrix','Bmatrix'))
for i in [196,197]:edit(i,('{x_0}^{x_0}','{x_a}^{x_b}'))
block(659,660,lambda s:vectors(s.replace("K'","K^e").replace("[f']",r'\{f^e\}').replace(r'\tag{4.5.7}\]'+'\n'+r'\[',r'\\ ').replace(r'\[',r'\[\begin{aligned}').replace(' = ',' &= ').replace(r'\]',r'\end{aligned}\tag{4.5.7}\]')))
line(671,r'''\[E\begin{bmatrix}0.375&-0.375\\-0.375&1.000\end{bmatrix}\begin{Bmatrix}U_1\\U_2\end{Bmatrix}=\begin{Bmatrix}9.167\\12.500\end{Bmatrix},\quad Q_2^2=-0.6255 U_2-8.333\]''')
page(199,vectors)
edit(199,('[f^1]',r'\{f^1\}'),('[f^2]',r'\{f^2\}'),('Q_1^2 + Q_1^3','Q_2^1 + Q_1^2'),('Q_1^1 + Q_1^2 = 0','Q_2^1 + Q_1^2 = 0'),('Q_1^3 = 5','Q_1^1 = 5'),('Q_1^2 = -30','Q_2^2 = -30'),(r'\sigma_i = Q_i^2',r'\sigma_x = Q_2^2'))
block(695,701,lambda s:vectors(s.replace('^s','^e').replace('_s','_e').replace('Q_1^e$','Q_i^e$')))
page(200,lambda s:re.sub(r'\\\[Q_1\^e = .*?\\\]',lambda m:r'\[Q_1^e=\left[-EA\frac{\dd u}{\dd x}\right]_{x_a},\quad Q_2^e=\left[EA\frac{\dd u}{\dd x}\right]_{x_b}\tag{4.5.11b}\]',s))
line(702,lambda s:s.replace('^s','^e').replace('_s','_e').replace('x_e','x_a').replace('h_1','h_e').replace('x_0','x_a').replace(r'\psi_1',r'\psi_i').replace(r'\psi_2',r'\psi_j').replace('K_{i1}','K_{11}').replace(r' = \int_0',r' \\ &= \int_0'))
edit(201,('^*','^e'),('Q_1^1 + Q_3^1','Q_2^1 + Q_1^2'),('Q_3^1','Q_1^2'),('Q_3^2','Q_2^2'))
page(201,vectors)
edit(202,('0.06063 &',r'\dfrac{0.06063}{96}, &'),('0.0001 &','0.0001, &'),('x=96} -','x=96^+} -'),('x=96} \\right]','x=96^-} \\right]'),('Q_1^1 \\end','Q_3^1 \\end'),('Q_1^1 + Q_1^2','Q_3^1 + Q_1^2'),('K_{31}^2 & K_{22}^2','K_{31}^2 & K_{32}^2'))
page(202,vectors)
block(744,770,table('4.5.1',raw.splitlines()[743].split('} ',1)[1],'rcccccccc',r'''& &\multicolumn{5}{c}{Linear} & \multicolumn{2}{c}{Quadratic}\\
\cmidrule(lr){3-7}\cmidrule(lr){8-9}
$x$ (in.) & Exact & $(1,1)^{1}$ & $(2,1)$ & $(3,2)$ & $(4,2)$ & $(6,2)$ & $(1,1)$ & $(2,1)$''','\n'.join(rows(749,767)),r'\small\setlength{\tabcolsep}{4pt}',r'\par\smallskip\begin{minipage}{.96\linewidth}\footnotesize '+raw.splitlines()[769]+r'\end{minipage}'))
edit(204,(r'\sigma_{zz}}{\partial \theta}',r'\sigma_{\theta z}}{\partial \theta}'),(r'\epsilon',r'\varepsilon'))
line(793,r'\[\frac{2\pi G}{h}\left(r_a+\frac12 h\right)\begin{bmatrix}1&-1\\-1&1\end{bmatrix}\begin{Bmatrix}U_1\\U_2\end{Bmatrix}=\begin{Bmatrix}Q_1^1\\Q_2^1\end{Bmatrix}\]')
line(801,lambda s:smaller(s.replace(r'\left[ \begin{array}{c}',r'\left\{ \begin{array}{c}').replace(r'\right] =',r'\right\} =').replace(r'\right]\tag',r'\right\}\tag')))
line(805,r'\[\frac{2\pi G}{6h}\begin{bmatrix}3h+14a&-(4h+16a)\\-(4h+16a)&16h+32a\end{bmatrix}\begin{Bmatrix}U_1\\U_2\end{Bmatrix}=\begin{Bmatrix}P/L\\0\end{Bmatrix}\tag{4.5.19}\]')
edit(206,('}_e^c','}_i^e'),(r'+ \bar{F}_i^e =',r'+ \bar{f}_i^e ='))
for i in [206,207]:page(i,vectors)
line(857,lambda s:s.split(' + ')[0].replace('pmatrix','Bmatrix')+' + '+s.split(' + ')[1].replace('pmatrix','Bmatrix').replace('{F}','{f}'))
edit(208,(r'\bar{F}_i^e',r'\bar{f}_i^e'))
edit(209,("\\vec{f}'",r'\bar f_i^e'))
block(874,881,r'''\begin{center}\small\setlength{\tabcolsep}{10pt}
\begin{tabular}{ccccc}
\toprule
Element & Global & Geometric & Material & \\
number & nodes & properties & property & Orientation\\
\midrule
1 & $1\quad 2$ & $A, h_1=L$ & $E$ & $\theta_1=0^\circ$\\
2 & $2\quad 3$ & $A, h_2=L$ & $E$ & $\theta_2=90^\circ$\\
3 & $1\quad 3$ & $A, h_3=\sqrt2 L$ & $E$ & $\theta_3=45^\circ$\\
\bottomrule
\end{tabular}
\end{center}''')
line(886,smaller)
line(893,r'''{\footnotesize\setlength{\arraycolsep}{2.75pt}
\[
[K]=\left[\begin{array}{cccccc}
\omit\hfil\smash{\raisebox{1.5em}{1}}\hfil&
\omit\hfil\smash{\raisebox{1.5em}{2}}\hfil&
\omit\hfil\smash{\raisebox{1.5em}{3}}\hfil&
\omit\hfil\smash{\raisebox{1.5em}{4}}\hfil&
\omit\hfil\smash{\raisebox{1.5em}{5}}\hfil&
\omit\hfil\smash{\raisebox{1.5em}{6}}\hfil\\[-1.15em]
K_{11}^1+K_{11}^3&K_{12}^1+K_{12}^3&K_{13}^1&K_{14}^1&K_{13}^3&K_{14}^3\\
&K_{22}^1+K_{22}^3&K_{23}^1&K_{24}^1&K_{23}^3&K_{24}^3\\
&&K_{33}^1+K_{11}^2&K_{34}^1+K_{12}^2&K_{13}^2&K_{14}^2\\
&\text{symm.}&&K_{44}^1+K_{22}^2&K_{23}^2&K_{24}^2\\
&&&&K_{33}^2+K_{33}^3&K_{34}^2+K_{34}^3\\
&&&&&K_{44}^2+K_{44}^3
\end{array}\right]\begin{matrix}1\\2\\3\\4\\5\\6\end{matrix}
\tag{4.6.12}\]}'''.replace(r'\[',r'\[').replace('\n\\[','\\vspace{1.5em}\n\\['))
line(895,r'''\[[K]=\frac{EA}L
\left[\begin{array}{cccc@{\quad\vert\quad}cc}
1.3536&0.3536&-1.0&0.0&-0.3536&-0.3536\\
&0.3536&0.0&0.0&-0.3536&-0.3536\\
&&1.0&0.0&0.0&0.0\\
&&&1.0&0.0&-1.0\\
\text{symm.}&\multicolumn{5}{c}{\hbox to 15.7em{\leaders\hbox{\kern2pt\vrule height .28ex depth -.23ex width 7pt\kern2pt}\hfill}}\\
&&&&0.3536&0.3536\\
&&&&&1.3536
\end{array}\right]\tag{4.6.13}\]''')
edit(210,('u_2^3 = U_2','u_1^2 = U_2'),('v_2^3 = V_2','v_1^2 = V_2'),('u_3^2 &= u_3^3','u_2^2 &= u_2^3'),('v_3^2 = v_3^3','v_2^2 = v_2^3'),('F_3^1 + F_3^3','F_3^1 + F_1^2'),('F_4^1 + F_4^3','F_4^1 + F_2^2'),('F_5^2 + F_5^3','F_3^2 + F_3^3'),('F_6^2 + F_6^3','F_4^2 + F_4^3'))
line(904,lambda s:s.replace('1','I').replace('$l$','$I$'))
edit(211,('F_{1x} = P','F_{3x} = P'),('F_{1y} = -2P','F_{3y} = -2P'),('for $U_3$ and $U_6$','for $U_5$ and $U_6$'))
line(935,r'''\[\begin{aligned}u_1^1&=v_1^1=u_2^1=v_2^1=0, &u_1^2&=v_1^2=u_1^3=v_1^3=0\\
u_2^2&=u_2^3=U_3=(3+2\sqrt2)\frac{PL}{EA}, &v_2^2&=v_2^3=V_3=-\frac{3PL}{EA}\end{aligned}\tag{4.6.25}\]''')
line(938,r'''\[\begin{aligned}
\bar u_1^1&=u_1^1\cos\theta_1+v_1^1\sin\theta_1=0\\
\bar u_2^1&=u_2^1\cos\theta_1+v_2^1\sin\theta_1=0\\
\bar u_1^2&=u_1^2\cos\theta_2+v_1^2\sin\theta_2=0\\
\bar u_2^2&=U_3\cos\theta_2+V_3\sin\theta_2=V_3=-\frac{3PL}{EA}\\
\bar u_1^3&=u_1^3\cos\theta_3+v_1^3\sin\theta_3=0\\
\bar u_2^3&=U_3\cos\theta_3+V_3\sin\theta_3=\frac{1}{\sqrt2}(U_3+V_3)=\frac{2PL}{EA}
\end{aligned}\tag{4.6.27}\]''')
edit(212,(r'\vec',r'\bar'),(r'\epsilon','e'))
for i in [210,211,212]:page(i,vectors)
edit(210,(r'\omit\hfil\smash{\raisebox{1.5em}',r'\omit\hfil\smash{\raisebox{1.9em}'),(r'\\[-1.15em]',r'\\[-.15em]'))
edit(213,('F_3^1','F_y^1'),('F_x^2 = 3P','F_y^2 = 3P'),(r'\quad (4.6.30\dd )',r'\tag{4.6.30d}'))
edit(214,('Q_i^e','Q_t^e'))
block(1023,1039,table('4.6.1',raw.splitlines()[1022].split('} ',1)[1],'rrrrr',raw.splitlines()[1024].removesuffix(r'\\'),'\n'.join(' & '.join(['$'+v[0].strip('$').replace(',','{,}')+'$']+['$'+q+'$' for q in v[1:]]) for v in [r.split(' & ') for r in rows(1026,1038)]),r'\setlength{\tabcolsep}{12pt}'))
line(1047,lambda s:s.replace('p =','p &=').replace(r'\\ +',r'\\ &\quad{}+'))
line(1051,lambda s:smaller(s.replace('cases','Bmatrix').replace(r'\mathbf{K} =',r'\mathbf{K} &=').replace(r'\mathbf{f} =',r'\mathbf{f} &=')))
line(1055,lambda s:s.replace(r'\[',r'\[\begin{aligned}').replace(r'\quad ',r'\\ ').replace(' = ',' &= ').replace(r'\tag',r'\end{aligned}\tag'))
def numbermatrix(entries,labels,side='left'):
 # Set the column numbers above each entry without adding an empty row.
 t=entries.split(r'\\')
 first=t[0].split('&')
 t[0]='&'.join(r'\overset{\smash{\raisebox{.9em}{\scriptsize '+lab+'}}}{'+v+'}' for lab,v in zip(labels,first))
 labels=r'\begin{matrix}'+r'\\'.join(labels)+r'\end{matrix}'
 data=r'\begin{bmatrix}'+r'\\'.join(t)+r'\end{bmatrix}'
 return labels+data if side=='left' else data+labels
line(1071,r'''\par\vspace{.9em}
\['''+numbermatrix(r'k_1&0&-k_1&0\\0&k_2&0&-k_2\\-k_1&0&k_1&0\\0&-k_2&0&k_2','1234')+r'''\begin{Bmatrix}U_1\\U_2\\U_3\\U_4\end{Bmatrix}=\begin{Bmatrix}Q_1^1\\Q_1^2\\Q_2^1\\Q_2^2\end{Bmatrix}\tag{4.6.43}\]''')
edit(219,('E_a A_a}{h_2}','E_s A_s}{h_2}'),('F_{BD}}{A_a}','F_{BD}}{A_s}'),('and $U_3$:','and $U_5$:'),('3U_1 - U_3','3U_1 - U_5'),(r'\text{kN}',r'\text{ kN}'))
page(219,vectors)
line(1093,r'''\par\vspace{.85em}
\[\begin{gathered}'''+numbermatrix(r'(3)^2\gamma&3(-1)\gamma\\(-1)3\gamma&(-1)^2\gamma','15')+r'''=10^{10}\begin{bmatrix}2700.00&-900.00\\-900.00&300.00\end{bmatrix}\\[1.65em]
'''+numbermatrix(r'(1.8)^2\gamma&(-1)1.8\gamma\\(-1)1.8\gamma&(-1)^2\gamma','25')+r'''=10^{10}\begin{bmatrix}972.00&-540.00\\-540.00&300.00\end{bmatrix}\end{gathered}\tag{4.6.46}\]''')
line(1095,lambda s:r'{\footnotesize\setlength{\arraycolsep}{3pt}'+s+'}')
line(1097,smaller)
edit(220,(r'Q_2^1 \\ Q_2^1',r'Q_1^2 \\ Q_2^1'),(r'\beta_3 = -1',r'\beta_5 = -1'),(r'U_3 \end{bmatrix}',r'U_5 \end{bmatrix}'),('U_3 = 0.28422','U_5 = 0.28422'))
page(220,lambda s:vectors(re.sub(r'(\d),(\d{3})',r'\1{,}\2',s.replace(',000','{,}000'))))
line(1103,lambda s:vectors(s.replace(r'\left\{ Q_1^1 \right\}',r'\begin{Bmatrix}Q_1^1\\Q_1^2\end{Bmatrix}')))
block(1105,1106,lambda s:smaller(s.replace(r'\tag{4.6.49b}\]'+'\n'+r'\[',r'\\').replace(r'\[',r'\[\begin{aligned}').replace(')_p =',')_p &=').replace(r'\tag',r'\end{aligned}\tag')))
def wide(s):
 return r'{\small\setlength{\arraycolsep}{3pt}'+vectors(s)+'}'
for n in [1121,1130,1192]:line(n,wide)
block(1127,1128,r'''\par\vspace{.95em}
\['''+numbermatrix(r'(-0.7071)^2&-(0.7071)^2\\-(0.7071)^2&(0.7071)^2','56').replace(r'\begin{bmatrix}',r'\gamma\begin{bmatrix}')+r'''=1.89\times10^{12}\begin{bmatrix}0.5&-0.5\\-0.5&0.5\end{bmatrix}\]''')
edit(222,('Q_3^1 + Q_3^2','Q_3^1 + Q_1^2'),('Q_4^1 + Q_4^2','Q_4^1 + Q_2^2'),('Q_5^1 + Q_5^2','Q_3^2 + Q_3^3'))
edit(223,('3i','3x'),('pmatrix','Bmatrix'),(r'\\ [0]',r'\\ {[0]}'),(r'\begin{bmatrix} [I]',r'\begin{bmatrix} {[I]}'))
edit(224,(r'Q_2^1 \\ Q_3^1 \\ Q_4^1',r'Q_1^2 \\ Q_2^1 \\ Q_2^2'),('and $U_3$ is','and $U_2$ is'))
line(1176,lambda s:s.replace(r'\mathbf{\hat{\Delta}} = \begin{bmatrix} U_1',r'\bm{\Delta} = \begin{bmatrix} U_1'))
edit(225,(r'0.6 Q_1^2',r'0.6 Q_1^1'),('0.6Q_1^2','0.6Q_1^1'),(r'Q_1^2 \\ Q_1^2',r'Q_1^1 \\ Q_1^2'),(r'($\alpha$)','(a)'),(r'\hat{u}_3 = u_1',r'\hat{u}_3 = u_t'),(r'\hat{v}_3 = u_4',r'\hat{v}_3 = u_n'))
edit(226,(r'\[10^6 \begin',r'\[10^8 \begin'),(r'Q_1^1 + Q_1^2 \\ Q_1^2 + Q_2^1 \\ Q_1^3 + Q_2^2 \\ Q_1^4 + Q_2^3',r'Q_1^1 + Q_1^3 \\ Q_2^1 + Q_2^3 \\ Q_3^1 + Q_1^2 \\ Q_4^1 + Q_2^2'),('3r','3t'),('3m','3n'),('1r','1x'),('Q_1^1 + Q_1^2 = P','Q_3^1 + Q_1^2 = P'))
for i in range(222,227):page(i,vectors)
for i in range(227,244):
 page(i,lambda s:re.sub(r'(?m)^(?:\\textbf\{)?Figure (P4\.\d+)\}? *$',r'\\bookfig{\1}{}',re.sub(r'(?m)^(?:\\textbf\{)?(4\.\d+(?:--4\.\d+)?)\}? ',r'\\problem{\1} ',s)))
def duo(i,k,l):
 a=r'\bookfig{P4.'+str(k)+'}{}'
 b=r'\bookfig{P4.'+str(l)+'}{}'
 assert a+'\n\n'+b in pages[i]
 edit(i,(a+'\n\n'+b,r'''\begin{figure}[htbp]\centering
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P4.%s}\figcap{P4.%s}{}\end{minipage}\hfill
\begin{minipage}[b]{.49\linewidth}\centering\input{figures/fig-P4.%s}\figcap{P4.%s}{}\end{minipage}
\end{figure}'''%(k,k,l,l)))
duo(230,7,8)
edit(229,('{3a}{14}','{39}{14}'),('Answer:',r'\emph{Answer:}'))
edit(230,('G_d','G_a'),('4,482','4.482'),('Answer:',r'\emph{Answer:}'))
line(1303,lambda s:s.replace(r'\[T_1 - T_0 =',r'\[\begin{aligned} T_1 - T_0 &=').replace(r'\right\} + ',r'\right\} \\ &\quad{}+ ').replace(r'\]',r'\end{aligned}\]'))
edit(234,('w_r(r)','w_e(r)'),('radii $R_1$','radii $R_i$'))
edit(235,('w_r(r)','w_e(r)'))
block(1371,1385,table('P4.23',raw.splitlines()[1370].split('} ',1)[1],'cccc',raw.splitlines()[1372].removesuffix(r'\\'),'\n'.join(rows(1374,1384)),r'\setlength{\tabcolsep}{12pt}'))
edit(237,('E_x = 30','E_s = 30'))
edit(238,('brass cylinder $E_b','brass cylinder ($E_b'))
duo(239,29,30)
duo(239,31,32)
duo(240,35,36)
edit(241,(r'+ v \frac',r'+ \nu \frac'),('\n(a) Construct','\n'+r'\begin{enumerate}[label=(\alph*)]'+'\n'+r'\item Construct'),('    (b) Develop',r'\item Develop'),('derived in part (a).','derived in part (a).\n'+r'\end{enumerate}'))
duo(241,38,39)
duo(241,40,41)
for i in range(227,244):
 page(i,lambda s:re.sub(r'\\bookfig\{(P4\.\d+)\}\{\}',r'\\begin{figure}[H]\\centering\\input{figures/fig-\1}\\figcap{\1}{}\\end{figure}',s.replace('[htbp]','[H]')))
edit(243,(r'\backsection{References',r'\clearpage\backsection{References'))
for i in list(pages):
 if i>243:del pages[i]
from finalize import finish
finish()
