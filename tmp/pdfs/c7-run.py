from base import *
edit(354,('x_0','x_a'))
move(357,r'\bookfig{7.1.3}',r'coordinate.}',357,r'\subsection{Approximation')
page(357,lambda s:s.replace('%\n\n\n','%\n'))
edit(357,(r'\mathbb{I}^',r'\right]^'),(r'\mathbb{I}',r'\left['),('Gauss-Legendre','Gauss--Legendre'))
edit(358,('x_e}','x_a}'),('Gauss-Legendre','Gauss--Legendre'))
line(87,lambda s:s.replace('aligned','gathered').replace('&=', '=').replace('& ',r'\quad '))
block(98,105,r'''\[\begin{array}{ll}
1.\ \text{Subparametric formulations:}&m<n\\
2.\ \text{Isoparametric formulations:}&m=n\\
3.\ \text{Superparametric formulations:}&m>n
\end{array}\tag{7.1.15}\]''')
ls=raw.splitlines()
def row(n):return ls[n-1].removesuffix(r'\\').strip()
def rows(a,b):return '\n'.join(row(i) for i in range(a,b+1,2))
block(138,154,table('7.1.1',ls[137].split('} ',1)[1],'cccccccc',row(140),rows(141,153),r'\renewcommand{\arraystretch}{1.68}\setlength{\tabcolsep}{11pt}'))
move(361,r'\begin{table}',r'\end{table}',361,'The weighting coefficients')
page(361,lambda s:s.replace('%\n\n\n','%\n'))
block(168,197,table('7.1.2',ls[167].split(' ',1)[1],'rcr',row(171),rows(172,194),ls[168]+r'\setlength{\tabcolsep}{19pt}',r'''
\par\smallskip
\begin{minipage}{.72\linewidth}\footnotesize
$^\dagger$ '''+ls[196][1:].replace('375','3/5')+r'\end{minipage}'))
edit(362,('0.23692668850','0.2369268850'),('0.3607615770','0.3607615730'))
line(209,lambda s:s.replace('i=1','l=1').replace('xi_i','xi_l').replace('w_i','w_l'))
line(217,lambda s:s.replace('i=1','l=1').replace('xi_i','xi_l').replace('W_i','W_l'))
block(224,232,table('7.1.3',ls[223].split('} ',1)[1],'lccc',row(226),rows(227,231),r'\setlength{\tabcolsep}{16pt}'))
move(364,r'\begin{table}',r'\end{table}',364,'The use of Gauss')
page(364,lambda s:s.replace('%\n\n\n','%\n'))
edit(364,('1.33343 ','1.333433 '))
edit(365,(r'where $\psi_1$',r'where $\psi_i$'))
edit(366,(r'$|\dd x|',r'[$\dd x'),('x_a)$\n','x_a)$]\n'))
for i in range(365,367):page(i,lambda s:s.replace('Gauss-Legendre','Gauss--Legendre').replace('Newton-Cotes','Newton--Cotes'))
edit(364,('[htbp]','[H]'))
line(276,lambda s:s.replace(r'\left[ x_b +',r'\left[ x_0 +'))
edit(369,('[X]',r'\{X\}'))
edit(370,('^c','^e'))
edit(371,('Gauss-Legendre','Gauss--Legendre'))
line(396,lambda s:r'{\small '+s.replace(' v ',r' \nu ').replace(r'\quad',r'\;')+'}')
for i in [371,372]:
 page(i,lambda s:re.sub(r'(?m)^ *\d+\. MODEL',r'\\item MODEL',s))
 page(i,lambda s:re.sub(r'(?<![A-Z])([ABCF]X) =',r'\\mathrm{\1} =',s))
edit(371,(r'\item MODEL = 1, NTYPE = 0',r'\begin{enumerate}\item MODEL = 1, NTYPE = 0'))
edit(372,('The time-dependent option',r'\end{enumerate}'+'\nThe time-dependent option'))
edit(367,(r'\begin{enumerate}',r'\begin{enumerate}\raggedright'))
line(427,r'''\[\begin{aligned}
 &\texttt{AX=AX0+AX1*X} & &(a=a_0+a_1x)\\
 &\texttt{BX=BX0+BX1*X} & &(b=b_0+b_1x)\\
 &\texttt{CX=CX0+CX1*X} & &(c=c_0+c_1x)\\
 &\texttt{FX=FX0+FX1*X+FX2*X*X} & &(f=f_0+f_1x+f_2x^2)
\end{aligned}\tag{7.2.2}\]''')
line(433,lambda s:s.replace(r'\text{ELX}',r'\text{ELK}',1).replace(r'\begin{aligned}',r'\begin{gathered}\begin{aligned}').replace(r'\\ \text{NPE} &=',r'\end{aligned}\\ \text{NPE} =').replace(r'\end{aligned}\]',r'\end{gathered}\]'))
line(438,lambda s:s.replace('i=1','I=1'))
block(450,463,r'''{\small\begin{verbatim}
      DO 100 NI = 1,NGP
      XI = GAUSPT(NI,NGP)
C Call subroutine SHP1D to evaluate the interpolation functions
C (SF) and their global derivatives (GDSF) at the Gauss point XI
      CALL SHP1D(XI,NPE,SF,GDSF,GJ)
      CONST = GJ*GAUSWT(NI,NGP)
      DO 20 I = 1,NPE
   20 X = X + SF(I)*ELX(I)
      AX = AX0 + AX1*X
      CX = CX0 + CX1*X
      DO 30 J = 1,NPE
      ELF(J) = ELF(J) + CONST*SF(J)*FX
      DO 30 I = 1,NPE
   30 ELK(I,J) = ELK(I,J) + CONST*(AX*GDSF(I)*GDSF(J)
                 + CX*SF(I)*SF(J))
\end{verbatim}}

In the same way, all the other coefficients (e.g., $M_{ij}^e$ and $f_i^e$) can be evaluated. Recall that the element properties (i.e., $K_{ij}^e$, $M_{ij}^e$, and $f_i^e$) are calculated by calling a suitable subroutine (\textbf{COEFFCNT} or \textbf{TRANSFRM}) for the field problem being analyzed within a loop with a counter based on the number of elements in the mesh (NEM).

\subsection{Assembly of Element Equations (Processor)}

The assembly of element equations should be carried out as soon as the element matrices are computed, rather than waiting till the element coefficients of all the elements are computed. The latter requires storage of the element coefficients of each element. In the former case, we can perform the assembly in the same loop in which a subroutine is called to calculate element matrices.

A feature of the finite element equations that enables us to save storage and computing time is the assembly of element matrices in upper-banded form. When element matrices are symmetric, the resulting global (or assembled) matrix is also symmetric, with many zeros away from the main diagonal. Therefore, it is sufficient to store only the upper \emph{half-band} of''')
line(473,lambda s:s.replace(r'1 \leq N \leq \text{NEM}',r'\substack{1\le N\le\text{NEM}\\1\le I,J\le\text{NPE}}'))
block(475,477,r'''\[\begin{aligned}
 \text{NEM} &= \text{number of elements in the mesh}\\
 \text{NPE} &= \text{number of nodes per element}\\
 \text{NDF} &= \text{number of degrees of freedom per element}
\end{aligned}\tag{7.2.7b}\]''')
line(482,lambda s:s.replace('$K_{ij}$','$K_{IJ}$'))
line(492,lambda s:s.replace('K_J^n','K_{ij}^m'))
line(493,lambda s:s.replace(r'K(\text{NR})(\text{NC})',r'K_{(\text{NR})(\text{NC})}'))
line(519,lambda s:vectors(s.replace(r'& \vdots \end{bmatrix}',r'& \end{bmatrix}')))
line(520,lambda s:s.replace('U_1','U_I').replace('F_1','F_I'))
line(521,lambda s:vectors(s.replace(r'\vdots & \vdots & \vdots & \vdots & \vdots & \vdots',r'\vdots & \vdots & \vdots & \vdots & & \vdots')))
line(525,lambda s:s.replace('K_{IS}','K_{iS}'))
line(533,lambda s:s.replace(r'\frac{a ',r'a\frac{'))
block(543,559,r'''\begin{center}\small
\begin{tabularx}{.91\linewidth}{@{}l>{\raggedright\arraybackslash}X@{}}
\toprule
'''+rows(544,558).replace('ISPV(1,','ISPV(I,').replace(')=',') = ')+r'''\\
\bottomrule
\end{tabularx}
\end{center}''')
hs=row(577).replace('†',r'$\dagger$').replace('‡',r'$\ddagger$')
def field(n):
 s=row(n).split(' & ')
 if n==580:s[8]='$c_0$'
 if n in [582,586,590]:s[4]='0.0';s[10:]=['0.0','$f_1$','$f_2$','0.0',r'$\rho_1$']
 if n==588:s[13]=r'$\rho_0$'
 if n==598:s[6:8]=['$(EI)_0$','$(EI)_1$'];s[14]=r'$\rho_I$'
 if n>=615:s=s[:4]+[r'\multicolumn{11}{l}{}']
 return ' & '.join(s).replace('v_{12}',r'\nu_{12}').replace('ED)','EI)').replace('Euler-Bernoulli','Euler--Bernoulli')
def catrows(a,b):
 return '\n'.join(field(n)+r'\\[4pt]' for n in range(a,b+1,2))
page(379,lambda s:r'\par\clearpage'+'\n'+s)
block(575,599,r'''\begin{table}[H]\centering
\tabcap{7.3.1}{'''+ls[574].split('} ',1)[-1]+r'''}
\fontsize{8.5}{10.2}\selectfont
\setlength{\tabcolsep}{2.65pt}
\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}X*{14}{c}@{}}
\toprule
'''+hs+r''' \\
\midrule
'''+catrows(578,598))
block(602,628,catrows(605,613)+r'''
\midrule
'''+catrows(615,619)+r'''
\bottomrule
\end{tabularx}
\begin{minipage}{\linewidth}\footnotesize
For field problems 17--19, these parameters are not read; instead, $E=\mathrm{SE}$, $A=\mathrm{SA}$, $L=\mathrm{SL}$, and so on are read for each member of the structure, where $\mathrm{SE}=$ modulus $E$, $\mathrm{SA}=$ cross-sectional area $A$, $\mathrm{SI}=$ moment of inertia $I$, $\mathrm{SL}=$ length $L$ of the member, $\mathrm{CN}=\cos\alpha$, $\mathrm{SN}=\sin\alpha$, etc. (see Table~7.3.2).\par\smallskip
$^*$ $S = GA$ and $K$ is the shear correction factor ($K = 5/6$).\par
$^\dagger$ For time-dependent problems only; when steady-state solution is required, set ITEM$=0$.\par
$^\ddagger$ For transient analysis only; the transient analysis option is not available in \textbf{FEM1D} for truss and frame problems.
\end{minipage}
\end{table}''')
edit(381,('U_{l+p}','U_{I+p}'),('Fem1D','FEM1D'))
page(378,lambda s:re.sub(r'(?m)^([A-Z]{4} & .+)(?<!\\)$',r'\1\\\\',s))
edit(377,(r'\textbf{Step 1.',r'\par\textbf{Step 1.'))
edit(379,('2.65pt','2.15pt'))
edit(381,('when $',r'\noindent when $'))
edit(380,(r'\origpage{369}%'+ '\n12.',r'\leavevmode\origpage{369}12.'),(r'\begin{minipage}',r'\par\smallskip\begin{minipage}'))
edit(381,(r'\noindent when',r'\clearpage\noindent when'))
a1=r'''Data Card 1
TITLE Title of the problem being solved (80 characters)
Data Card 2
MODEL Model equation being solved (see below)
NTYPE Type of problem solved (see below)
+MODEL = 1, NTYPE = 0: A problem of MODEL EQUATION (3.2.1)
+MODEL = 1, NTYPE = 1: A circular DISK (PLANE STRESS)
+MODEL = 1, NTYPE $>$ 1: A circular DISK (PLANE STRAIN)
+MODEL = 2, NTYPE = 0: A Timoshenko BEAM (RIE) problem
+MODEL = 2, NTYPE = 1: A Timoshenko PLATE (RIE) problem
+MODEL = 2, NTYPE = 2: A Timoshenko BEAM (CIE$^\ddagger$) problem
+MODEL = 2, NTYPE $>$ 2: A Timoshenko PLATE (CIE) problem
+MODEL = 3, NTYPE = 0: A Euler--Bernoulli BEAM problem
+MODEL = 3, NTYPE $>$ 0: A Euler--Bernoulli circular plate
+MODEL = 4, NTYPE = 0: A plane TRUSS problem
+MODEL = 4, NTYPE = 1: A Euler--Bernoulli FRAME problem
+MODEL = 4, NTYPE = 2: A Timoshenko (CIE) FRAME problem
ITEM Indicator for transient analysis
+ITEM = 0, Steady-state solution
+ITEM = 1, Transient analysis of PARABOLIC equations
+ITEM = 2, Transient analysis of HYPERBOLIC equations
+ITEM = 3, Eigenvalue analysis
Data Card 3
IELEM Type of finite element
+IELEM = 0, Hermite cubic finite element
+IELEM = 1, Linear Lagrange finite element
+IELEM = 2, Quadratic Lagrange finite element
NEM Number of elements in the mesh
Data Card 4
ICONT Indicator for continuity of data for the problem
+ICONT = 1, Data (AX,BX,CX,FX and mesh) is continuous
+ICONT = 0, Data is element dependent
NPRNT Indicator for printing of element/global matrices
+NPRNT = 0, Not to print element or global matrices but postprocess the solution and print
+NPRNT = 1, Print Element 1 coefficient matrices only but postprocess the solution and print
+NPRNT = 2, Print Element 1 and global matrices but NOT postprocess the solution
+NPRNT $>$ 2, Not to print element or global matrices and NOT postprocess the solution
Skip Cards 5--15 for TRUSS/FRAME problems (MODEL=4), and read Cards 5--15 only if MODEL $\ne 4$.
SKIP cards 5--9 if data is discontinuous (ICONT = 0).
Data Card 5
DX(I) Array of element lengths. DX(1) denotes the global coordinate of Node 1 of the mesh; DX(I) (I = 2, NEM1) denotes the length of the (I $-$ 1)st element, where NEM1 = NEM + 1, and NEM denotes the number of elements in the mesh.
Cards 6--9 define the coefficients in the model equations. All coefficients are expressed in terms of GLOBAL coordinate $x$. See Table~7.2.1 for the meaning of the coefficients.'''
def cards(start,end,first=None):
 data=first.splitlines() if first else [row(n) for n in range(start,end+1) if row(n)]
 s=r'''\par\clearpage
\begin{table}[H]\centering
'''+(r'\tabcap{7.3.2}{Description of the input variables to the program \textbf{FEM1D}}' if first else r'\caption*{\textcolor{BodyBlue}{\textbf{Table~7.3.2}}\enspace\emph{Continued}}')+r'''
\footnotesize
\begin{tabularx}{\linewidth}{@{}>{\bfseries\color{Ink}}p{23mm}>{\raggedright\arraybackslash}X@{}}
\toprule
'''
 for t in data:
  t=t.strip().removesuffix(' &').replace('• ','').replace(' _____','').replace(' & ',' ').replace('1th','Ith').replace('(I,I)','(I,1)')
  if t in ['\\begin{tabular}{cc}','\\end{tabular}','(Table~7.3.2 continued)']:continue
  t=t.removeprefix(r'\textbf{').removesuffix('}') if t.startswith(r'\textbf') else t
  if t.startswith('Data Card'):
   s+=r'\multicolumn{2}{@{}l@{}}{\small\bfseries\color{BodyBlue}'+t+r'}\\[-2pt]\cmidrule(l){1-2}'+'\n'
   continue
  if t.startswith(('SKIP','Skip','Cards','READ','Give','VMPC(..',r'$\text{SV}')):
   s+=r'\multicolumn{2}{@{}>{\raggedright\arraybackslash}p{\linewidth}@{}}{'+t+r'}\\'+'\n';continue
  if t.startswith('+'):s+=' & '+t[1:]
  else:
   var,desc=t.split(' ',1)
   if desc.startswith(r'Connectivity of the element: $\text'):desc=r'Connectivity of the element: NOD(N,I) = global node number corresponding to the Ith node of element N (I = 1,NPE)'
   s+=var+' & '+desc
  s+=r'\\'+'\n'
 return s+r'''\bottomrule
\end{tabularx}
\end{table}'''
block(654,708,cards(654,708,a1))
block(711,806,cards(711,806))
block(809,937,cards(809,937).replace('HF & Angle',' & Angle').replace('Intensity & of','HF & Intensity of'))
block(940,1003,cards(940,1003).replace('(1 = 1 to NMPC)','(I = 1 to NMPC)').replace('1(1,','1(I,').replace('2(1,','2(I,').replace('VMPC(1)','VMPC(I)').replace('INCOND >','INCOND $>$').replace('VMPC(..','VMPC(.,'))
for i in range(382,386):
 edit(i,(r'\par\clearpage',''))
 page(i,lambda s:'\\par\\clearpage\n'+s.replace('[-2pt]\\cmidrule(l){1-2}',r'[1pt]').replace(r'\footnotesize',r'\fontsize{10}{11.3}\selectfont'))
line(1005,lambda s:r'\noindent '+s.replace('format"','format”'))
for i in range(382,386):
 edit(i,(r'\fontsize{10}{11.3}',r'\fontsize{9}{10.6}'),(r'\small\bfseries',r'\bfseries'))
for i in range(382,386):
 edit(i,(r'>{\bfseries\color{Ink}}p{23mm}',r'>{\bfseries}l@{\hspace{8mm}}'),(r'\fontsize{9}{10.6}',r'\fontsize{10}{11.3}'))
for i in range(382,386):
 page(i,lambda s:s.replace(r'\multicolumn{2}{@{}l@{}}',r'\addlinespace[3pt]\multicolumn{2}{@{}l@{}}').replace(r'\fontsize{10}{11.3}',r'\fontsize{10}{11.7}'))
edit(385,('conditions INCOND =','conditions\\newline INCOND ='),('conditions INCOND $','conditions\\newline INCOND $'))
edit(386,(r'\[\frac{',r'\[-\frac{'),(r'k = 50 \text{ W/(m}^2',r'k = 50 \text{ W/(m}'),('array DX(1)','array DX(I)'),('DX = {',r'DX = \{'),('0.0125}.',r'0.0125\}.'))
page(386,lambda s:'\\clearpage\n'+s)
def listing(a,b,k=None,title=None,continued=False,custom=None,space=0):
 t=ls[a-1]
 if not k:k=int(re.search(r'Box 7.3.(\d+)',t)[1])
 if not title:title=r'\emph{Continued}' if continued else re.sub(r'^(?:\\topic\{|\\textbf\{)?Box 7\.3\.\d+\}?\s*','',t).removesuffix('}')
 heading=r'\textcolor{BodyBlue}{\bfseries Box~7.3.%d}\enspace '%k+title
 if not continued:heading=r'\hypertarget{box.7.3.%d}{}'%k+heading
 lines=[]
 for n in range(a+1,b+1):
  x=row(n).strip()
  if not x or x.startswith((r'\begin{tabular}',r'\end{tabular}')):continue
  x=re.sub(r'\\examplehead\{(.+?)\}\{(.*)\}',r'Example \1\2',x)
  x=x.replace('~',' ').replace('FEMID','FEM1D').replace('NSGV','NSSV').replace('Hermit e','Hermite').replace('0.00000 E','0.00000E').replace('matrix, {ELK}','matrix, [ELK]').removesuffix(' &')
  if x=='*** ANALYSIS OF MODEL 1, AND TYPE 0 PROBLEM *** (see the code below)':x=x.replace(' (see','\n        (see')
  if x.startswith(('Element coefficient','Element source','SOLUTION','Global coordinates','Coefficients of','X &','OUTPUT from','Element type','*** ANALYSIS')) and lines:lines.append('')
  if x.count(' & ')==1:
   u,v=x.split(' & ')
   x=u.ljust(space or max(23,len(u)+3))+v
  elif x.count(' & ')>1:x=''.join('%14s'%j for j in x.split(' & '))
  elif 'E+' in x or 'E-' in x:
   if re.fullmatch(r'[-.0-9E+ ]+',x):x=''.join('%14s'%j for j in x.split())
  lines.append(x)
 code=custom if custom else '\n'.join(lines)
 print(k,max(map(len,code.splitlines()))) if max(map(len,code.splitlines()))>80 else None
 block(a,b,r'''\par\medskip\noindent
\begin{minipage}{\linewidth}
\small\raggedright '''+heading+r'''\par
{\color{BodyBlue}\rule{\linewidth}{.65pt}}
\fontsize{10}{11.8}\selectfont
\begin{verbatim}
'''+code+r'''
\end{verbatim}
\vspace{-.6\baselineskip}{\color{Guide}\rule{\linewidth}{.35pt}}
\end{minipage}\par''')
for i in [387,388,389,390]: page(i,lambda s:r'\par\clearpage'+'\n'+s)
listing(1023,1052,space=34)
listing(1054,1098)
listing(1101,1139,continued=True)
listing(1141,1170)
listing(1173,1213,continued=True)
listing(1225,1284)
edit(390,*[(f'GLX({i})',f'GLX({i})             Data for Element {i}') for i in range(1,4)],(r'\bookfig{7.3.2}',r'\bookfig{7.3.2}'))
for i in range(391,398):page(i,lambda s:r'\par\clearpage'+'\n'+s)
def mono(t):
 return re.sub(r'(?<![a-zA-Z])([ABCF]X[012]|DX|[A-Z]{3,})(?![a-zA-Z])',r'\\mathrm{\1}',t)
def centerprog(t):return mono(t.replace('aligned','gathered').replace('&=', '=').replace('& ',r'\quad '))
line(1293,centerprog)
line(1295,centerprog)
line(1297,mono)
listing(1301,1329)
edit(391,('10^6','10^8'),('m}^4','m}^3'),(r'm}^2\text{-}',r'm}\cdot'),('125.6637E08        0.0','12.56637E08 0.0    '),('NSS V','NSSV'),('NN BC','NNBC'),('array {DX}',r'array \{DX\}'),('FEMID','FEM1D'))
listing(1332,1404)
edit(392,('0.35223E+05','0.55223E+05'),('[ELF]','{ELF}'))
for n in [1418,1419,1424,1425,1426,1519,1528,1529,1533]:line(n,mono)
for n in range(1432,1459,2):ls[n-1]=ls[n-1].replace('&  &','&').replace('& 0.0 &','0.0 &')
listing(1429,1459)
listing(1461,1477)
listing(1480,1511,continued=True,custom='''Coefficients of the differential equation:
   AX0=0.7000E+10    AX1=0.7000E+10
   BX0=0.0000E+00    BX1=0.0000E+00
   CX0=0.0000E+00    CX1=0.0000E+00
   FX0=0.6250E+04    FX1=0.6250E+04    FX2=0.0000E+00

Element coefficient matrix, [ELK]:
   0.10500E+11  -0.10500E+11
  -0.10500E+11   0.10500E+11

Element source vector, {ELF}:
   0.41667E+04   0.52083E+04

SOLUTION (values of PVs) at the NODES:
   0.21111E-05   0.12381E-05   0.00000E+00''')
line(1522,'')
for n in [1518,1532]:line(n,lambda s:re.sub(r'\$[^$]+\$',lambda m:mono(m[0]),s))
line(1531,r'''\[u(0)=0\ \text{(by symmetry)},\quad Q_1^1=-(r\sigma_r)_0=0\ \text{at }r=R_0\ \text{(stress-free condition)}\]''')
listing(1536,1564)
listing(1566,1590)
edit(396,('v_{12}',r'\nu_{12}'),('0.0 0.50 ','0.0 0.50 0.50'.ljust(9)),('0.0 1.0 ','0.0 1.0 0.0 '),('NTYPE=1: A circular DISK (PLANE STRAIN)','NTYPE>1: A circular DISK (PLANE STRAIN)'),('NTYPE=2: A Timoshenko PLATE','NTYPE>2: A Timoshenko PLATE'),('NTYPE=0: A Euler-Bernoulli Circular','NTYPE>0: A Euler-Bernoulli Circular'))
listing(1593,1661,continued=True)
edit(396,('0.0 0.50 0.50    ','0.0 0.50 0.50'),('0.0 1.0 0.0    ','0.0 1.0 0.0'))
for i in range(398,403):page(i,lambda s:r'\par\clearpage'+'\n'+s)
line(1667,lambda s:s.replace(r'+ \frac{u}',r'+ \nu\frac{u}',1).replace(r'\quad \sigma_{\theta\theta} = \frac{E}{1-\nu^2} \left( \frac',r'\quad \sigma_{\theta\theta} = \frac{E}{1-\nu^2} \left( \nu\frac'))
line(1685,lambda s:s.replace('U_3','U_5'))
for n in range(1690,1730):
 if not row(n):continue
 f=row(n).split(' & ')
 ls[n-1]=' '.join(f[:3]).strip()+' & '+f[3].replace(',j',',J')+('        Data for Element '+f[3][4] if f[3].startswith('NOD') else '')
listing(1687,1730)
p11='''2                      NSPV
3 1  0.0               ISPV(1,1), ISPV(1,2), VSPV(1)
4 1  0.0               ISPV(2,1), ISPV(2,2), VSPV(2)
0                      NSSV
0                      NNBC
2                      NMPC
1 1     5 1     3.2      -1.0 0.0   0.0
2 1     5 1     1.33333  -1.0 0.0 970.0
                IMC1(1,1),IMC1(1,2),IMC2(1,1),IMC2(1,2),
                                     (VMPC(1,I),I=1 to 4)

OUTPUT from program FEM1D by J. N. REDDY

Multipoint constraint information:
 1       1       5       1
 0.32000E+01     -0.10000E+01      0.00000E+00     0.00000E+00
 2       1       5       1
 0.13333E+01     -0.10000E+01      0.00000E+00     0.97000E+03'''
for n in [1767,1782,1797]:
 p11+='\n\n'+row(n)+'\n'
 p11+='\n'.join(row(i).replace(' &  &  & ','     ') for i in range(n+2,n+11,2))+'     FX2 = 0.0000E+00'
listing(1733,1810,continued=True,custom=p11)
for n in range(1816,1825,2):
 t=ls[n-1].split('} ',1)[-1].split(r' \end')[0]
 ls[n-1]='\n'.join(''.join('%14s'%v for v in x.split(' & '))for x in t.split(r' \\ '))
listing(1813,1824,continued=True)
edit(401,('Euler-Bernoulli','Euler--Bernoulli'),('Forces at','\nForces at'))
edit(402,('Euler-Bernoulli','Euler--Bernoulli'),('EJ','EI'))
for n in range(1836,1862):
 if n in [1838,1839,1840,1842,1847,1852,1856] or not row(n):continue
 if n==1843:continue
 if re.search('[ABCF]X[01]|[A-Z]{4}',row(n)):line(n,mono)
edit(402,(r'\[AX(=GAK)',r'\[\mathrm{AX}(=GAK)'),('BX0(=EI)',r'\mathrm{BX0}(=EI)'),('AX1 = 0.0',r'\mathrm{AX1} = 0.0'),('$NPE',r'$\mathrm{NPE}'),('$NSSV',r'$\mathrm{NSSV}'))
edit(399,('area ($A',r'\noindent area ($A'))
edit(402,('for the Euler',r'\noindent for the Euler'))
page(401,lambda s:re.sub(r'(?m)^(\d\.\d{5}E\+0[07] +[-0])',r'   \1',s))
for i in range(403,407):page(i,lambda s:r'\par\clearpage'+'\n'+s)
for a,j in [(1869,9),(2011,4)]:
 for n in range(a,a+41,2):
  f=row(n).split('&')
  v=' '.join(' '.join(f[:j]).split())
  if n==1879:v='0.0 0.0'
  if n==1885:v='0.0 0.0 0.0'
  ls[n-1]=v+' & '+f[j].strip()+('        Data for Element '+f[j].strip()[4] if 'NOD(' in f[j] else '')
listing(1865,1930,space=29)
ls[1952]=ls[1952].replace('0.66667E+06 0.66667E+06','0.66667E+06 0.16667E+06')
listing(1933,2004,continued=True)
edit(404,('NOIDES','NODES'),('[ELF]','{ELF}'),('x is the local','\nx is the local'))
ls[2090]='-0.24364E-02'
ls[2059]='Element length, H ..... = 0.6000E+01'
ls[2067]=row(2068).replace(' & ','    ')
listing(2007,2092,space=29)
edit(405,('0.583333E+07','0.58333E+07'),('Properties of Element','\nProperties of Element'))
listing(2095,2135,continued=True)
for i in range(407,413):page(i,lambda s:r'\par\clearpage'+'\n'+s)
def flat(a,b):
 v=[]
 for n in range(a,b+1):
  x=row(n)
  if not x or x.startswith((r'\begin',r'\end')):continue
  if x.startswith('Example'):v.append(x.replace('~',' '));continue
  x=' '.join(x.replace('&',' ').split())
  t=re.split(r' (?=[A-Za-z])',x,maxsplit=1)
  v.append((t[0].ljust(39)+' '.join(t[1:])).rstrip())
 return '\n'.join(v)
truss=flat(2146,2188)+'\n\n'+row(2190)+'\n\n'+row(2192)+'\n'+row(2194)+'\n\n'+row(2196).replace(' (second','\n(second')+'\n'
for n in [2198,*range(2199,2210,2)]:
 v=ls[n-1].removesuffix(r'\\').split('&')
 truss+='\n'+v[0].strip().ljust(6)+''.join(t.strip().rjust(14)for t in v[1:])
listing(2144,2210,custom=truss)
edit(408,('the Euler-Bernoulli',r'\noindent the Euler--Bernoulli'),('two Euler-Bernoulli','two Euler--Bernoulli'))
plane=flat(2223,2267)
listing(2221,2267,custom=plane)
listing(2270,2275,continued=True,custom=plane.replace('(a)','(b)').replace('Euler-Bernoulli','TIMOSHENKO').replace('4 1 0','4 2 0'))
page(409,lambda s:s+r'''

The next two examples deal with the use of \textbf{FEM1D} for eigenvalue and time-dependent problems (see Chapter~6).

\examplehead{7.3.10}{(Natural Vibration of a Cantilever Beam)}
Here, we consider natural vibrations of a cantilever beam (see Example~6.1.2). The input data for all variables is the same as in the static analysis. In addition, we must input $c_{t0}$ and $c_{t1}$. For the Timoshenko beam theory, $c_{t0}$ denotes the inertia $\rho A$, and $c_{t1}$ denotes the rotatory inertia $\rho I$. The eigenvalue solver used in \textbf{FEM1D} requires the matrix $[B]$ in $[A]\{x\}=\lambda[B]\{x\}$ to be positive-definite. Hence, $c_{t0}$ and $c_{t1}$ should be nonzero; otherwise, the mass matrix coefficients associated with $\Psi$ will be zero. When rotary inertia is omitted in the Timoshenko beam theory, a small value for the inertia coefficient is used in order to ensure positive-definiteness of the mass matrix.

The input files for the natural vibrations of the cantilever beam by the two types of elements are given in Box~7.3.16. The reader can investigate the convergence characteristics of the elements in improving the accuracy of the fundamental frequency with the use of \textbf{FEM1D}.
''')
listing(2278,2340,custom=flat(2279,2340).replace('Example 7.3.10(b)','\nExample 7.3.10(b)'))
edit(410,('Big|_{t=1}','Big|_{x=1}'))
edit(411,('$c_1 = 1.0$','$c_t = 1.0$'))
for n in [2354,2356]:line(n,lambda s:r'\['+mono(s.strip('$').replace('$, $',r',\quad ')).replace('CT0',r'\mathrm{CT0}').replace('CT1',r'\mathrm{CT1}')+r'\]')
def heat(k):
 s=f'''Example 7.3.11({"ab"[k-1]}): Transient heat conduction in a plane wall (Set {k})
1 0 1                 MODEL, NTYPE, ITEM
1 2                   IELEM, NEM
1 1                   ICONT, NPRNT
0.0 0.5 0.5           DX(I)
1.0 0.0               AX0, AX1
0.0 0.0               BX0, BX1
0.0 0.0               CX0, CX1
0.0 0.0 0.0           FX0, FX1, FX2
1                     NSPV
1 1 0.0               ISPV(I, J), VSPV(I)
0                     NSSV
{k-1}                     NNBC
0                     NMPC
'''
 if k==2:s+='5 1 1.0 0.0           INBC, VNBC, UREF\n'
 return s+'''1.0 0.0               CT0, CT1
0.05 0.5 0.0          DT, ALFA, GAMA
1 20 1                INCOND, NTIME, INTVL
0.0 1.0 1.0           GU0(I)'''
listing(2358,2362,custom=heat(1)+'\n\n'+heat(2))
edit(412,(r'\text{GU0}(1) = \{0.0, 1.0, 1.0, \dots\}',r'\text{GU0}(I) = [0.0, 1.0, 1.0, \dots]'))
edit(413,('psi_t','psi_i'),('phi_t','phi_i'),('x_0','x_a'),('358h^2','35h_e^3'),('523h_c','523h_e'),('Newton-Cotes','Newton--Cotes'),('Gauss-Legendre','Gauss--Legendre'),('Answer:',r'\emph{Answer:}'))
edit(414,('K_x','K_s'))
page(415,lambda s:re.sub(r'\bv\b',r'\\nu',s))
line(2494,r'''\[\begin{aligned}
 &w(x,t)=\\
 &\left\{\begin{aligned}
 &\frac{2P_0L^3}{\pi^4 EI}\sum_{i=1}^\infty\frac1{i^4}\sin\frac{i\pi c}{L}\sin\frac{i\pi x}{L}
 \left[\frac{1}{1-T_i^2/4\tau^2}\left(\sin\frac{\pi t}{\tau}-\frac{T_i}{2\tau}\sin\omega_i t\right)\right],\quad 0\le t\le\omega\tau\\[5pt]
 &\frac{2P_0L^3}{\pi^4 EI}\sum_{i=1}^\infty\frac1{i^4}\sin\frac{i\pi c}{L}\sin\frac{i\pi x}{L}
 \left[\frac{\frac{T_i}{\tau}\cos\frac{\pi\tau}{T_i}}{T_i^2/4\tau^2-1}\sin\omega_i\bigl(t-\tfrac12\tau\bigr)\right],\quad t\ge\tau
 \end{aligned}\right.
\end{aligned}\]''')
edit(416,(r'\frac{T_i}{i^2}',r'\frac{T_1}{i^2}'))
for i in range(413,418):
 page(i,lambda s:re.sub(r'(?m)^(?:\\textbf\{)?(7\.\d+(?:--7\.\d+)?)\}? ',r'\\problem{\1} ',s))
 page(i,lambda s:re.sub(r'(?m)^Figure (P7\.\d+)$',r'\\bookfig{\1}{}',s))
edit(417,(r'\problem{7.54}',r'''\begin{figure}[htbp]
\centering
\begin{minipage}{.31\linewidth}\centering
\input{figures/fig-P7.53}\figcap{P7.53}{}
\end{minipage}\hfill
\fcolorbox{Guide}{Light}{\begin{minipage}{.32\linewidth}\centering\footnotesize
$E=30\times10^6$ psi, $\nu=0.3$,\\[4pt]
$\rho=733\times10^{-6}$ lb/in.$^3$,\\[4pt]
$L=30$ in., $P_0=10^3$ lbs,\\[4pt]
$A=0.25$ in.$^2$, $\Delta t=10^{-6}$ s
\end{minipage}}\hfill
\begin{minipage}{.31\linewidth}\centering
\input{figures/fig-P7.54}\figcap{P7.54}{}
\end{minipage}
\end{figure}
\problem{7.54}'''),('Verrujit','Verruijt'),('Holoman','Holoman'))
for i in [417,418]:
 page(i,lambda s:re.sub(r'\\begin\{enumerate\}\n\\item (Carslaw|Budynas|Bathe|Hughes|Carnahan)',lambda m:r'\begin{enumerate}[start='+dict(Carslaw='10',Budynas='15',Bathe='19',Hughes='21',Carnahan='22')[m[1]]+']\n\\item '+m[1],s))
edit(417,('[htbp]','[H]'))
for i in list(pages):
 if i>418:del pages[i]
from finalize import finish
finish()
