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
for i in list(pages):
 if i>176:del pages[i]
from finalize import finish
finish()
