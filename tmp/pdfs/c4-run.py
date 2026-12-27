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
for i in list(pages):
 if i>184:del pages[i]
from finalize import finish
finish()
