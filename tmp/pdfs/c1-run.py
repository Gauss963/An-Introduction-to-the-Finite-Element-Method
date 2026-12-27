from base import *
line(13,'')
line(16,'')
line(34,lambda s:s+'\n'+raw.splitlines()[36]+'\n'+raw.splitlines()[38])
line(37,'')
line(39,'')
edit(15,('dv_x',r'\dd v_x'),(r'$\dot{\theta} +',r'$\ddot{\theta} +'),('$R(N)$',r'$R\,(\mathrm{N})$'))
edit(16,(r'\frac{\pi}{2}',r'\frac{g}{\ell}'),(r'$g$ ($\text{W/m}^2$)',r'$g$ ($\text{W/m}^3$)'))
edit(17,('_{+','_{x+'),('_{-}', '_x'),(r'W/(m\textsuperscript{-2}·C)',r'$\mathrm{W/(m\cdot{}^\circ C)}$'))
edit(18,(r'\theta^+',r"\theta''"),('e^',r'\e^'))
line(118,'')
line(116,lambda s:raw.splitlines()[117]+'\n\n'+s)
edit(19,('$N/m^',r'$\mathrm{N/m}^'),('stress-strain','stress--strain'))
edit(20,("using Hooke's law",r"using \emph{Hooke's law}"))
edit(15,('\n\n\n\n','\n'))
edit(19,('is the net\n\n\n','is the net\n'))
edit(22,('u_{t+1}','u_{i+1}'),('u_t =','u_i ='),('Runga-Kutta','Runga--Kutta'))
line(186,'')
line(184,lambda s:raw.splitlines()[185]+'\n\n'+s)
edit(23,('_{x=x_0}','_{x=x_i}'),('sequel,\n\n\n','sequel,\n'))
line(183,r'''\[\begin{aligned}
  -(\theta_{i-1}-2\theta_i+\theta_{i+1})+(m\Delta x)^2\theta_i &=0 \\
  \text{or}\qquad -\theta_{i-1}+[2+(m\Delta x)^2]\theta_i-\theta_{i+1} &=0
\end{aligned}\tag{1.3.7}\]''')
line(200,r'''\[\begin{array}{rrrrcr}
2.0625\theta_1 & -\theta_2 & & & = & 300 \\
-\theta_1 & +2.0625\theta_2 & -\theta_3 & & = & 0 \\
& -\theta_2 & +2.0625\theta_3 & -\theta_4 & = & 0 \\
& & -\theta_3 & +1.0875\theta_4 & = & 0
\end{array}\tag{1.3.10}\]''')
line(198,lambda s:s.replace(r'\pi \dd ',r'\pi d').replace('300',r'300\,^\circ\mathrm C'))
edit(24,(r'\dots \dots \dots',r'\cdots\quad\cdots\quad\cdots'))
line(220,'')
line(223,'')
line(218,lambda s:raw.splitlines()[219]+'\n\n'+raw.splitlines()[222]+'\n\n'+s)
edit(25,('can be\n\n\n','can be\n'))
edit(26,('%\n\n\n','%\n'))
line(234,'')
line(231,lambda s:raw.splitlines()[233]+'\n\n'+s)
edit(27,('%\n\n\n','%\n'))
line(245,'')
edit(28,('3. \\emph',r'\item \emph'),('4. \\emph',r'\item \emph'))
page(28,lambda s:s+'\\end{enumerate}\n')
for i,a,b in [(29,275,277),(30,288,290),(32,306,308)]:
 line(b,'')
 line(a,lambda s:raw.splitlines()[b-1]+'\n\n'+s)
 page(i,lambda s:s.rstrip()+'\n')
edit(29,('mass center',r'\emph{mass center}'),('the geometric centroid',r'the \emph{geometric centroid}'))
edit(30,("e'",'e'))
edit(31,('T_r(r)','T_e(r)'))
line(305,r'''\[\begin{aligned}
T_1(r) &= \sum_{j=1}^n T_j^{(1)} \psi_j^{(1)}(r), & R_i &\le r \le R_i + h_1 \quad \text{(first interval)} \\
T_2(r) &= \sum_{j=1}^n T_j^{(2)} \psi_j^{(2)}(r), & R_i + h_1 &\le r \le R_i + h_1 + h_2 \quad \text{(second interval)} \\
&\vdots \\
T_N(r) &= \sum_{j=1}^n T_j^{(N)} \psi_j^{(N)}(r), & R_i + h_1 + \cdots + h_{N-1} &\le r \le R_0 \quad \text{($N$th interval)}
\end{aligned}\tag{1.4.13}\]''')
edit(33,('T_j(r)','T_e(r)'),('_{T_0}^{T_0}','_{r_a}^{r_b}'))
edit(34,('"Accuracy"','“Accuracy”'),('"convergence"','“convergence”'))
line(356,'')
line(360,'')
line(388,'')
line(391,'')
line(407,r'\problem{1.1} Newton’s second law can be expressed as')
for i in [37,38]:
 page(i,lambda s:re.sub(r'\\quad \((\d)\)\\\]',r'\\tag{\1}\\]',s))
page(38,lambda s:re.sub(r'\n1\.(\d) ',r'\n\\problem{1.\1} ',s))
edit(38,('1.3,4','1.3.4'),('Shanrock','Shamrock'),('], u_',r'],\qquad u_'),(r'\begin{enumerate}',r'\begingroup\small\begin{enumerate}[nosep,leftmargin=2em]'),(r'\end{enumerate}',r'\end{enumerate}\endgroup'))
page(38,lambda s:re.sub(r'"(.*?)"',r'“\1”',s))
edit(32,(', & R_i',r',\quad R_i'))
page(32,lambda s:s.replace(r'\le r \le',r'\le r \le'))
for i in list(pages):
 if i>38:del pages[i]
for i in pages:
 page(i,lambda s:s.replace(r'\dd }',r'\dd}').replace(r'\dd ^',r'\dd^').replace(r'\mathbf R',r'\mathbf{R}'))
save()
