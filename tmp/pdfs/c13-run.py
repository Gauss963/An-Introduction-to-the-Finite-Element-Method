from base import *
ls=raw.splitlines()
def row(n):return ls[n-1].removesuffix(r'\\').strip()
def box(k,title,code,lead='',cont=False,size=10,step=11.8):
 heading=(r'\hypertarget{box.13.%s}{}'%k if not cont else '')+r'\textcolor{BodyBlue}{\bfseries Box~13.%s}\enspace '%k+title
 return r'''\par\medskip\noindent
\begin{minipage}{\linewidth}
\small\raggedright '''+heading+r'''\par
{\color{BodyBlue}\rule{\linewidth}{.65pt}}
'''+(lead+r'\par' if lead else '')+r'''
\fontsize{%g}{%g}\selectfont
\begin{verbatim}
'''%(size,step)+code.strip('\n')+r'''
\end{verbatim}
\vspace{-.6\baselineskip}{\color{Guide}\rule{\linewidth}{.35pt}}
\end{minipage}\par'''
edit(674,('program FEM2D.',r'program \textbf{FEM2D}.'))
for i in [673,675]:page(i,lambda s:re.sub(r'(?m)^\\textbf\{([A-Z0-9]+):\}',r'\\par\\smallskip\\noindent\\textbf{\1:}',s))
def vars(s):
 s=s.replace(r'\begin{tabular}{cc}',r'\begin{center}\small\begin{tabularx}{\linewidth}{@{}lX@{}}\toprule').replace(r'\end{tabular}',r'\bottomrule\end{tabularx}\end{center}').replace('\n\n','\n')
 s=re.sub(r'\$([A-Z]{2,}(\(.*?\))?)\$',r'\\texttt{\1}',s)
 s=re.sub(r'\$((?:G)?DSF\(.*, I\)) = ',r'\\texttt{\1} $= ',s)
 s=s.replace(r'\xi_{NI}, \eta_{NI}) =$ $DET * GAUSWT(NI, NGP) * GAUSWT(NJ, NGP)$',r'\xi_{\mathrm{NI}}, \eta_{\mathrm{NJ}}) =$ \newline\texttt{DET * GAUSWT(NI, NGP) * GAUSWT(NJ, NGP)}')
 return s
block(77,103,vars)
edit(676,('$SF$',r'\texttt{SF}'),('$GDSF$',r'\texttt{GDSF}'))
code=r'''      DO 40 I = 1, 2
      DO 40 J = 1, 2
        GJ(I, J) = 0.0
        DO 40 K = 1, NPE
   40   GJ(I, J) = GJ(I, J) + DSF(I, K)*ELXY(K, J)

      DET = GJ(1, 1)*GJ(2, 2) - GJ(1, 2)*GJ(2, 1)
      GJINV(1, 1) = GJ(2, 2)/DET
      GJINV(2, 2) = GJ(1, 1)/DET
      GJINV(1, 2) = -GJ(1, 2)/DET
      GJINV(2, 1) = -GJ(2, 1)/DET

      DO 50 I = 1, 2
      DO 50 J = 1, NPE
        GDSF(I, J) = 0.0
        DO 50 K = 1, 2
   50   GDSF(I, J) = GDSF(I, J) + GJINV(I, K)*DSF(K, J)'''
block(110,128,row(128)+'\n')
edit(677,(r'\Omega^*',r'\Omega^e'),('^{1l}','^{11}'),('$ELK(I, J)$',r'\texttt{ELK(I, J)}'))
block(132,135,r'\[\begin{gathered}'+r'\\ '.join(r'\texttt{'+row(n)+'}'for n in range(132,136))+r'\end{gathered}\tag{13.3.2}\]')
line(140,r'''\[\begin{aligned}
 &\texttt{ELK(I, J) = A00 * S00(I, J) + A11 * S11(I, J) + A12 * S12(I, J)}\\
 &\qquad\qquad \texttt{+ A21 * S12(J, I) + A22 * S22(I, J)}
\end{aligned}\]''')
pages[677]=pages[677].replace(row(128),row(128)) if False else pages[677]
pages[676]=pages[676].replace(row(105),row(105)+'\n'+box('3.1',row(110).split('} ',1)[1],code,row(112)))
code=''
for n in range(145,224,2):
 a=row(n)
 if n in (149,153,161,169,171,187,189,197,201,205,207):code+='\n'
 if n in (151,155,157,159,163,165,167):a='     '+a
 elif n in (185,221,223):a='  '+a
 elif n in (145,147,169,187,197,199,205):a='C     '+a.replace(r'$S_{ij}^{\alpha\beta}$','S_ij^(alpha,beta)')
 else:a=' '*(10 if 175<=n<=183 or 211<=n<=219 else 6)+a
 code+=a.replace('0.5555555D0','0.55555555D0').replace('GDSF(I, I)','GDSF(1, I)')+'\n'
block(143,223,box('3.2',row(143).split('13.3.2 ')[1][:-1],code,step=12.2))
for n in (229,231):line(n,vectors)
line(233,lambda s:vectors(s).replace('[S','{}[S'))
line(240,lambda s:s.replace('S_{21}','S_{11}'))
lead=row(246)+r'\par\smallskip '+r'\\ '.join(row(n) for n in range(249,253))+r'\par\smallskip '+row(254)+' '+row(255)+r'\par\smallskip '+row(258)+r'\par\smallskip '+row(261)+' '+row(262).replace('^{ag}',r'^{\alpha\beta}')
code=''
for n in [*range(265,271),273,274,277,*range(280,288),290,291]:
 t=row(n).replace('1401','140 I').replace('1801','180 I')
 if n==277:code+='\nC     '+t+'\n\n'
 else:code+=('  'if n in (273,274,290,291)else '          'if 284<=n<=287 else '        'if 282<=n<=283 else '      ')+t+'\n'
block(244,292,box('3.3',row(244).split('} ',1)[1],code,lead,size=10,step=12))
edit(681,('u_i, v_j','u_i, v_i'),('degees','degrees'),('Eqs.(','Eqs. ('),('Fem2D','FEM2D'),('c_i ','c_t '))
for j,n in enumerate((313,323,325,327),1):line(n,lambda s:s.replace('Case %d.'%j,r'\par\smallskip\noindent\hangindent=4em\textbf{Case %d.}\enspace'%j))
def cards(a,b):
 s=r'''\begin{table}[H]\centering
'''+(r'\tabcap{13.4.1}{'+row(342).split('} ',1)[1]+'}' if a==342 else r'\caption*{\textcolor{BodyBlue}{\textbf{Table~13.4.1}}\enspace\emph{Continued}}')+r'''
\fontsize{10}{11.8}\selectfont
\begin{tabularx}{\linewidth}{@{}>{\bfseries}l@{\hspace{6mm}}>{\raggedright\arraybackslash}X@{}}
\toprule
'''
 for n in range(a,b+1):
  t=row(n).replace('• ','').replace(' & ',' ').removeprefix('& ')
  if n==342 or not t or t.startswith((r'\begin',r'\end','(Table')):continue
  if t.startswith((r'\topic',r'\textbf')):
   s+=r'\addlinespace[3pt]\multicolumn{2}{@{}l@{}}{\bfseries\color{BodyBlue}'+t.split('{')[1][:-1]+r'}\\[1pt]'+'\n'
   continue
  t=t.replace(' > ',r' $>$ ').replace(' < ',r' $<$ ').replace('I = 2$, $y','J = 2$, $y').replace('/I2','/12').replace('^*','*')
  t=re.sub(r' global (x|y) axis',r' global $\1$ axis',t)
  t=re.sub(r' the (xy|xz|yz) plane',r' the $\1$ plane',t)
  if n in (376,382,390,678,680):
   t=re.sub(r' (?=(?:ITEM|NEIGN|NVCTR|ALFA|GAMA) = |NEIGN \$>\$ 1 Stability)',r'\\newline ',t)
   t=t.replace(r'\textsuperscript{1}',r'$\dagger$').replace(' {C.S.',r'\newline $\dagger$C.S.').replace('2/MAXEGN*(1-2*ALFA)}','2/[MAXEGN*(1-2*ALFA)]').replace('For schemes',r'\newline For schemes').replace('Crank-Nicolson','Crank--Nicolson')
  if t.startswith(('Skip','Data Card','Cards','Read the following','The following cards','***')):
   s+=r'\multicolumn{2}{@{}>{\raggedright\arraybackslash}p{\linewidth}@{}}{'+t+r'}\\'+'\n'
   continue
  if n in (370,449,450,515,516,517,536,537,538,588,589,646,647,648,649,650) or re.match(r'^\w+ (?:=|\$>\$)',t):s+=' & '+t
  else:
   m=re.match(r'^(\w+(?:\([^)]+\))?) *(.*)',t)
   s+=m[1]+' & '+m[2]
  s+=r'\\'+'\n'
 return s+r'''\bottomrule
\end{tabularx}
\end{table}'''
for i,(a,b) in enumerate([(342,425),(428,496),(499,580),(583,652),(655,697)],683):
 block(a,b,cards(a,b))
 pages[i]='\\par\\clearpage\n'+pages[i]
from bs4 import BeautifulSoup
def redo(n):return BeautifulSoup((root/'ocr2'/f'{n}.html').read_text(),'html.parser')
def par(n,j):return redo(n).find_all('p')[j].decode_contents().replace('<b>',r'\textbf{').replace('</b>','}').replace('–','--')
def fields(code):
 return r'''\par\smallskip\noindent{\small
\begin{tabularx}{\linewidth}{@{}lX@{}}
'''+code.replace('\n',' \\\\\n')+r'''
\end{tabularx}}\par\smallskip\noindent '''
line(706,fields(r'''NX & Number of elements in the $x$ direction
NY & Number of elements in the $y$ direction
$(X_0,Y_0)$ & Global coordinates of global node 1, which is located at the lower left corner of the domain (see Fig.~13.4.1)
DX(I) & The array of element lengths along the $x$ direction
DY(I) & The array of element lengths along the $y$ direction''')+par(6880,1)+'\n\n'+par(6881,0)+'\n'+fields('''NEM & Number of total elements in the mesh
NNM & Number of total nodes in the mesh
NRECL & Number of line-segment records''')+r'''For each line segment, read the following variables:
'''+fields('''NOD1 & First node number on the line segment
NODL & Last node number on the line segment
NODINC & Increment between two consecutive nodes on the line
(X1, Y1) & Global coordinates of the first node, NOD1 on the line
(XN, YN) & Global coordinates of the last node, NODL on the line
RATIO & Ratio of the first element length to the last element length''')+'Similar information on the elements is read as follows:\n'+fields('NRECEL & Number of rows of elements')+par(6882,0)+'\n'+fields('''NEL1 & First element number in the row
NELL & Last element number in the row
NODINC & Increment between respective nodes of consecutive elements in the row
NPE & Number of nodes per element
NODE(I) (I = 1, NPE) & Nodal connectivity for element NEL1''')+par(6882,1))
for i in [688,689,690,691]:pages[i]='\\clearpage\n'+pages[i].replace('subcoutine','subroutine')
def title(n):return row(n).split('} ',1)[1]
def listing(a,b,sp=44):
 rows=[]
 for n in range(a,b+1):
  if not row(n):continue
  if not '&' in row(n):
   rows.append('\n'+row(n).replace('~',' ')+'\n');continue
  fields=[t.strip() for t in row(n).split('&')]
  comment=fields.pop()
  fields=[x for x in fields if x]
  if len(fields)==8 and '.' in fields[3]:
   text=' %2s  %2s  %s  %s  %s  %-7s  %-7s  %s'%tuple(fields)
  else:text=' '.join(x.rjust(3) for x in fields)
  rows.append((text.ljust(sp)+comment).rstrip())
 return '\n'.join(rows)
block(715,776,box('4.1',title(715),listing(717,775),step=11.4))
block(778,803,box('4.2',title(778),listing(780,802),step=11.4))
code='''  8                                             NRECEL
  1   7  2  2  6     1  3 21  2 12 11
  2   8  2  2  6     1 21 19 11 20 10
  9  15  2  2  6    19 21 39 20 30 29
 10  16  2  2  6    19 39 37 29 38 28           NEL1,NELL,IELINC,NODINC,
 17  23  2  2  6    37 39 55 38 47 46           NPE,NOD(I,J)
 18  24  2  2  6    39 57 55 48 56 47
 25  31  2  2  6    55 57 73 56 65 64
 26  32  2  2  6    57 75 73 66 74 65

(d) Mesh of quadratic (nine-node) quadrilaterals [see Fig. 13.4.2(d)]:

'''+listing(782,802,48).replace(' 32  81',' 16  81')+'''

  4                                             NRECEL
  1   4  1  2  9     1  3 21 19  2 12 20 10 11
  5   8  1  2  9    19 21 39 37 20 30 38 28 29  NEL1,NELL,IELINC,NODINC,
  9  12  1  2  9    37 39 57 55 38 48 56 46 47  NPE,NOD(I,J)
 13  16  1  2  9    55 57 75 73 56 66 74 64 65'''
block(806,809,box('4.2',r'\emph{Continued}',code,cont=True)+r'''
\subsection{Applications (Illustrative Examples)}
In this section, the input data to \textbf{FEM2D} for several example problems are discussed. The example problems are selected from those discussed in Chapters~8--12. For a description of the variables used in the input data, see Table~13.4.1.

\examplehead{13.4.1}{(Poisson's Equation)}
We consider the Poisson equation
\[-\nabla^2 u=1\ \text{ in }\Omega,\qquad u=0\ \text{ on }\Gamma\]
where $\Omega$ is a square of two units and $\Gamma$ denotes the boundary of $\Omega$. Due to the biaxial symmetry, we can use a quadrant of the domain to solve the problem using the finite element method. We represent the computational domain by two different meshes: (1) mesh of linear triangles [Fig.~13.4.3(a)], and (2) mesh of linear rectangles [Fig.~13.4.3(b)].''')
edit(693,('ISPV}(1, 1)','ISPV}(I, J)'),('VSPV}(1)','VSPV}(I)'),('$a_i$ and $a_j$','$a_x$ and $a_y$'))
line(821,lambda t:re.sub(r'\bA[012][0XY]',lambda m:r'\text{'+m[0]+'}',t).replace('FO','F0').replace(' &',' ').replace(' &=',' =').replace(' =',' =').replace(r'\begin{aligned}',r'\begin{gathered}').replace(r'\end{aligned}',r'\end{gathered}'))
code=''
for start,mesh in [(831,'triangles'),(863,'rectangles')]:
 code+=f'Example 13.4.1: Solution of the Poisson equation (mesh of {mesh})\n'
 for n in range(start,start+14):
  t=row(n)
  if n in (838,870):t='0.0   0.0   0.0   0.0   0.0'
  code+='  '+t.ljust(42)+row(n+15)+'\n'
 code+='\n'
block(827,891,box('4.3',title(827),code))
def coeff(a,b):
 return '\n'.join('      '+row(n).replace('.....','.'*24) for n in range(a,b+1))
block(893,909,box('4.4',title(893),'''Example 13.4.1: Solution of the Poisson equation on a square domain

           OUTPUT  from  program  FEM2DV2.5  by J. N. REDDY

               ANALYSIS  OF  A  POISSON/LAPLACE  EQUATION

  COEFFICIENTS OF THE DIFFERENTIAL EQUATION

'''+coeff(903,909)))
def outdata(a,b,fmt):
 return '\n'.join(fmt%tuple(x.strip() for x in row(n).split('&')) for n in range(a,b+1,2))
def variables(a,b):
 return '\n'.join('    '+row(n).rsplit('=',1)[0].rstrip('. ').ljust(44,'.')+'= '+row(n).rsplit('=',1)[1].strip() for n in range(a,b+1))
def cont(k,t,**kw):return box('4.'+str(k),r'\emph{Continued}',t,cont=True,**kw)
block(912,966,cont(4,'''  CONTINUOUS SOURCE COEFFICIENTS:

'''+coeff(916,918)+'''

    ******* A STEADY-STATE PROBLEM is analyzed *******
    *** A mesh of   TRIANGLES   is chosen by user ***

  FINITE ELEMENT MESH INFORMATION:

'''+variables(925,932)+'\n\n'+variables(933,933)+'''

  Node    x-coord.    y-coord.     Speci. primary & secondary variables
                                        (0, unspecified; >0, specified)
                                         Primary DOF    Secondary DOF
  -------------------------------------------------------------------
'''+outdata(940,956,'    %s   %s  %s               %s               %s')+'''

  NUMERICAL INTEGRATION DATA:

'''+variables(961,966),step=14))
block(969,1011,cont(4,'''    SOLUTION:

    Node    x-coord.     y-coord.      Primary DOF
    ----------------------------------------------
'''+outdata(974,990,'      %s    %s  %s    %s')+'\n\n'+row(993)+'''

 x-coord.    y-coord.  -a11(du/dx) -a22(du/dy) Flux Mgntd Orientation
 --------------------------------------------------------------------
'''+outdata(996,1010,'%s  %s  %s  %s  %s  %8s')))
edit(696,('k_y = k_x','k_x = k_y'),('12.5 \\text{ W/(m}^2','12.5 \\text{ W/(m}'))
block(1019,1027,r'\begin{center}\small'+ '\n'+r'\\[4pt] '.join('{}'+row(n).replace('BETA(D)','BETA(I)')for n in range(1019,1028,2))+'\n'+r'\end{center}')
edit(697,('q_t','q_x'),('Fig 13','Fig.~13'))
block(1034,1093,box('4.5',title(1034),'''Example 13.4.2: Convective heat transfer in a square region
 0    1    0    0                              ITYPE,IGRAD,ITEM,NEIGN
 1    4    1    0                              IELTYP,NPE,MESH,NPRNT
 8    8                                        NX,NY
 0.0  0.125  0.125  0.125  0.125  0.125  0.125
      0.125  0.125                             X0,DX(I)
 0.0  0.125  0.125  0.125  0.125  0.125  0.125
      0.125  0.125                             Y0,DY(I)

 17                                            NSPV
  1 1   10 1   19 1   28 1   37 1   46 1   55 1   64 1   73 1
 74 1   75 1   76 1   77 1   78 1   79 1   80 1   81 1       ISPV(I,J)
100.0  100.0  100.0  100.0  100.0  100.0  100.0  100.0  500.0
500.0  500.0  500.0  500.0  500.0  500.0  500.0  500.0       VSPV(I)
 0                                             NSSV

 12.5    0.0    0.0                            A10, A1X, A1Y
 12.5    0.0    0.0                            A20, A2X, A2Y
  0.0                                          A00

  1                                            ICONV
 16                                            NBE; IBN, BETA, TINF
  1 10.0  100.0    2 10.0  100.0    3 10.0  100.0    4 10.0  100.0
  5 10.0  100.0    6 10.0  100.0    7 10.0  100.0    8 10.0  100.0
  8 10.0  100.0   16 10.0  100.0   24 10.0  100.0   32 10.0  100.0
 40 10.0  100.0   48 10.0  100.0   56 10.0  100.0   64 10.0  100.0
  1 2   1 2   1 2   1 2   1 2   1 2   1 2   1 2   2 3   2 3
  2 3   2 3   2 3   2 3   2 3   2 3                          INOD(I,J)

  0.0    0.0    0.0                            F0, FX, FY''',step=12.6))
for n,k in [(1103,'r'),(1104,'z')]:line(n,lambda t:t.replace('k_+','k_'+k))
edit(700,(r'\text{ \cdot }',r'\cdot '))
for i in (698,699,700):pages[i]='\\clearpage\n'+pages[i]
for i in (689,690,698,699):
 page(i,lambda s:re.sub(r'\\origpage\{(\d+)\}%\n\\bookfig\{([^}]+)\}\{(.*)\}',r'\\begin{figure}[H]\\centering\\origpage{\1}%\n\\input{figures/fig-\2}\\figcap{\2}{\3}\\end{figure}',s))
def data(t,width=43):
 return '\n'.join((' '+a.split('|')[0].ljust(width)+a.split('|')[1] if '|'in a else a) for a in t.splitlines())
block(1127,1130,box('4.6',r'The input data to program \textbf{FEM2D} for the flow of an inviscid fluid around a cylinder.',data('''Example 13.4.3(a): Flow around a circular cylinder (VEL.POTENTIAL)
 0   1   0   0|ITYPE,IGRAD,ITEM,NEIGN
 0   3   2   0|IEL, NPE, MESH, NPRNT

  *** See TABLE 13.4.1(a) for the MESH2DG input ***

 5|NSPV
21 1   22 1   23 1   24 1   25 1|ISPV(I,J)
 0.0    0.0    0.0    0.0    0.0|VSPV(I)
 3|NSSV
 1 1    6 1   11 1|ISSV(I,J)
 0.5    1.0    0.5|VSSV(I)
 1.0    0.0    0.0|A10, A1X, A1Y
 1.0    0.0    0.0|A20, A2X, A2Y
 0.0|A00
 0|ICONV
 0.0    0.0    0.0|F0, FX, FY

Example 13.4.3(b): Flow around a circular cylinder(STRM FUNCN)
 0   2   0   0|ITYPE,IGRAD,ITEM,NEIGN
 0   3   2   0|IELTYP,NPE,MESH,NPRNT

  *** See TABLE 13.4.1(a) for the MESH2DG input ***

13|NSPV
  1 1   2 1   3 1   4 1   5 1   10 1   15 1   20 1   25 1
 6 1   11 1   16 1   21 1|ISPV(I,J)
  0.0   0.0   0.0   0.0   0.0    0.0    0.0    0.0    0.0
 1.0    2.0    2.0    2.0|VSPV(I)
 0|NSSV

*** Remaining data is the same as in Example 13.4.3(a) above ***'''))+r'''

For eigenvalue analysis, we set ITEM = 1 and NEIGN = 1; for the transient analysis, we set ITEM = 1 (parabolic equation) and NEIGN = 0. In addition, we must input the following parameters:

\topic{\emph{Eigenvalue Analysis}}
NVALU (number of eigenvalues to be printed) and NVCTR (if eigenvectors to be printed).

\topic{\emph{Transient Analysis}}
\begin{center}
NTIME = 20,\quad NSTP = 21,\quad ($>$ NTIME),\quad INTVL = 1\\
INTIAL = 0,\quad DT = 0.05,\quad ALFA = 0.5,\quad GAMA = 0.5 (not used)\\
C0 = 1.0,\quad CX = 0.0,\quad CY = 0.0
\end{center}''')
grid=''' 1   4   1   0|IELTYP,NPE,MESH,NPRNT
 4   4|NX,NY
 0.0  0.25  0.25  0.25  0.25|X0,DX(I)
 0.0  0.25  0.25  0.25  0.25|Y0,DY(I)
 9|NSPV
'''
coefs=''' 1.0   0.0   0.0|A10, A1X, A1Y
 1.0   0.0   0.0|A20, A2X, A2Y
 0.0|A00
 0|ICONV
'''
eigs='343256 253701 253701 196500 196500 174127 174127 164145 106945 106945 845720 845720 497442 273714 273714 499854'.split()
block(1139,1141,box('4.7',title(1139),data('''Example 13.4.4: EIGENVALUE ANALYSIS of a parabolic equation
 0   0   1   1|ITYPE,IGRAD,ITEM,NEIGN
16   0|NVALU, NVCTR
'''+grid+'''  5 1   10 1   15 1   20 1   21 1
22 1   23 1   24 1   25 1|ISPV
'''+coefs+''' 1.0   0.0   0.0|C0, CX, CY
    S O L U T I O N (from FEM2D):
       Number of Jacobi iterations .... NROT = 371''')+'\n'+'\n'.join('       E I G E N V A L U E  (%2d) = 0.%sE+0%d'%(j,t,3 if j<=10 else 2 if j<=15 else 1) for j,t in enumerate(eigs,1)),step=12.3))
block(1144,1148,box('4.8',title(1144),data('''Example 13.4.4: TRANSIENT ANALYSIS of a parabolic equation
 0   0   1   0|ITYPE,IGRAD,ITEM,NEIGN
'''+grid+'''  5 1   10 1   15 1   20 1   21 1   22 1
23 1   24 1   25 1|ISPV
 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0|VSPV
 0|NSSV
'''+coefs+''' 1.0   0.0   0.0|F0, FX, FY
 1.0   0.0   0.0|C0, CX, CY
20     21    1     0|NTIME,NSTP,INTVL,INTIAL
 0.05  0.5   0.5   1.0E-3|DT,ALFA,GAMA,EPSLN

   Edited output from FEM2D

    *TIME* = 0.50000E-01       Time Step Number = 1
    S O L U T I O N :

    Node     x-coord.       y-coord.        Primary DOF
    ----------------------------------------------------
     1      0.00000E+00    0.00000E+00      0.49867E-01
     2      0.25000E+00    0.00000E+00      0.49718E-01
     3      0.50000E+00    0.00000E+00      0.48620E-01
     4      0.75000E+00    0.00000E+00      0.41808E-01

    *TIME* = 0.10000E+01       Time Step Number = 20
    S O L U T I O N :

    Node     x-coord.       y-coord.        Primary DOF
    ----------------------------------------------------
     1      0.00000E+00    0.00000E+00      0.29621E+00
     2      0.25000E+00    0.00000E+00      0.28037E+00
     3      0.50000E+00    0.00000E+00      0.23065E+00
     4      0.75000E+00    0.00000E+00      0.14053E+00'''),step=14))
block(1151,1168,box('4.9',title(1151),data('''Example 13.4.4: Natural vibration of a rectangular membrane
 0   0   2   1|ITYPE,IGRAD,ITEM,NEIGN
10   0|NVALU, NVCTR
 1   4   1   0|IELTYP,NPE,MESH,NPRNT
 4   4|NX,NY
 0.0   1.0   1.0   1.0   1.0|X0,DX(I)
 0.0   0.5   0.5   0.5   0.5|Y0,DY(I)
16|NSPV
  1 1   2 1   3 1   4 1   5 1   6 1  10 1  11 1
 15 1  16 1  20 1  21 1  22 1  23 1  24 1  25 1
12.5   0.0   0.0|A10, A1X, A1Y
12.5   0.0   0.0|A20, A2X, A2Y
 0.0|A00
 0|ICONV
 2.5   0.0   0.0|C0, CX, CY

Example 13.4.4: Transient analysis of a rectangular membrane
 0   0   2   0|ITYPE,IGRAD,ITEM,NEIGN
 1   4   1   0|IELTYP,NPE,MESH,NPRNT
 4   4|NX,NY
 0.0   0.5   0.5   0.5   0.5|X0,DX(I) (a quadrant)
 0.0   0.25  0.25  0.25  0.25|Y0,DY(I) (is used)
 9|NSPV
 5 1  10 1  15 1  20 1  21 1  22 1  23 1  24 1  25 1  ISPV
 0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0  VSPV
 0|NSSV
12.5   0.0   0.0|A10, A1X, A1Y
12.5   0.0   0.0|A20, A2X, A2Y
 0.0|A00
 0|ICONV
 0.0   0.0   0.0|F0, FX, FY
 2.5   0.0   0.0|C0, CX, CY
20     21    1     1|NTIME,NSTP,INTVL,INTIAL
 0.025 0.5   0.5   1.0E-3|DT,ALFA,GAMA,EPSLN
 0.400    0.375    0.300    0.175    0.0
 0.375    0.35156  0.28125  0.16406  0.0
 0.300    0.28125  0.225    0.13125  0.0
 0.175    0.16406  0.13125  0.076563 0.0
 0.0      0.0      0.0      0.0      0.0    Ini. cond., GLU(I)
 0.0      0.0      0.0      0.0      0.0
 0.0      0.0      0.0      0.0      0.0
 0.0      0.0      0.0      0.0      0.0
 0.0      0.0      0.0      0.0      0.0
 0.0      0.0      0.0      0.0      0.0    Ini. cond., GLV(I)'''),step=13))
for i in range(701,705):pages[i]='\\clearpage\n'+pages[i]
for i in range(705,710):pages[i]='\\clearpage\n'+pages[i]
line(1175,r'''\begin{center}
ITYPE = 1,\quad IGRAD = 1,\quad ITEM = 0 (for static analysis)\\
ITEM = 1 (for transient analysis),\quad NEIGN = 0\\
NX = 6,\quad NY = 4,\quad NSPV = 47\\
AMU $(=\mu)=1.0$,\quad PENLTY $(=\gamma)=10^8$
\end{center}
Box 13.4.10 contains the complete input data for the $6\times4$ mesh of nine-node elements for the transient case. For additional details, see Examples 10.6.1 and 10.6.4.
'''+box('4.10',r'The input data to program \textbf{FEM2D} for the transient analysis of fluid squeezed between plates (Example~13.4.5).',data('''Example 13.4.5: TRANSIENT ANALYSIS of fluid squeezed between plates
  1    1    1    0|ITYPE,IGRAD,ITEM,NEIGN
  2    9    1    0|IEL, NPE, MESH, NPRNT
  6    4|NX, NY
  0.0  1.0  1.0  1.0  1.0  1.0  1.0|X0, DX(I)
  0.0  0.5  0.5  0.5  0.5|Y0, DY(I)
 47|NSPV
   1 1   1 2   2 2   3 2   4 2   5 2   6 2   7 2   8 2   9 2
  10 2  11 2  12 2  13 2  14 1  27 1  40 1  53 1  66 1  79 1
  92 1 105 1 105 2 106 1 106 2 107 1 107 2 108 1 108 2 109 1
 109 2 110 1 110 2 111 1 111 2 112 1 112 2 113 1 113 2 114 1
 114 2 115 1 115 2 116 1 116 2 117 1 117 2     ISPV(I,J)
   0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0
   0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0
   0.0   0.0  -1.0   0.0  -1.0   0.0  -1.0   0.0  -1.0   0.0
  -1.0   0.0  -1.0   0.0  -1.0   0.0  -1.0   0.0  -1.0   0.0
  -1.0   0.0  -1.0   0.0  -1.0   0.0  -1.0     VSPV(I)
  0|NSSV
  1.0    1.0E8|AMU,PENLTY
  0.0    0.0    0.0|F0, FX, FY
  1.0    0.0    0.0|C0, CX, CY
 20     50      1      0|NTIME,NSTP,INTVL,INTIAL
  0.1    0.5    0.25   1.0E-3|DT, ALFA, GAMA, EPSLN'''),step=14)+r'''

The next example deals with plane elasticity problem of Examples 11.7.2 and 11.7.3.''')
line(1185 if 'ISSV' in row(1185) else 1186,lambda s:'{\\small '+s+'}')
edit(706,('}(1, J)','}(I, J)'),('}(1) =','}(I) ='))
beam=''' 2   9   1   0|IELTYP,NPE,MESH,NPRNT
 4   1|NX, NY
 0.0   2.5   2.5   2.5   2.5|X0, DX(I)
 0.0   2.0|Y0, DY(I)
 4|NSPV
 9 1   18 1   18 2   27 1|ISPV
'''
elas=''' 1|LNSTRS
30.0E06  30.0E06  0.25  12.0E06  1.0|E1,E2,ANU12,G12,THKNS
'''
block(1193,1196,box('4.11',title(1193),data('''Example 13.4.6: Natural vibration of a beam by plane elasticity
 2   0   2   1|ITYPE,IGRAD,ITEM,NEIGN
10   0|NVALU,NVCTR
'''+beam+elas+''' 8.8255E-03   0.0   0.0|C0, CX, CY

Example 13.4.6: Transient analysis of a beam by plane elasticity
 2   1   2   0|ITYPE,IGRAD,ITEM,NEIGN
'''+beam+''' 0.0   0.0    0.0    0.0|VSPV
 3|NSSV
 1 2   10 2   19 2|ISSV
-50.0 -200.0 -50.0|VSSV
'''+elas+''' 0.0    0.0    0.0|F0, FX, FY
 8.8255E-03    0.0   0.0|C0, CX, CY
20     21      1     0|NTIME,NSTP,INTVL,INTIAL
 0.25E-03      0.5   0.5   1.0E-3|DT,ALFA,GAMA,EPSLN'''),step=12.4)+r'''

The next two examples are concerned with plate bending problems (see Chapter~12).

\examplehead{13.4.7}{(Bending of a Plate)}
Consider bending of a square plate under uniformly distributed load. The $1\times1$ mesh of Hermite elements and $4\times4$ mesh of nine-node elements are used to model the square plate. Only rectangular elements are allowed:

\topic{\emph{Classical Plate Theory (CPT)} (ITYPE = 4 or 5)}
\[\text{ITYPE}=5\ \text{(conforming element)},\quad \text{IGRAD}=1\]''')
block(1205,1207,box('4.12',title(1205),data('''Example 13.4.7: Bending of a simply-supported plate (SDT)
 3    1    0    0|ITYPE,IGRAD,ITEM,NEIGN
 1    4    1    0|IEL, NPE, MESH, NPRNT
 4    4|NX, NY
 0.0  1.25  1.25  1.25  1.25|X0, DX(I)
 0.0  1.25  1.25  1.25  1.25|Y0, DY(I)
27|NSPV
  1 2   1 3   2 3   3 3   4 3   5 1   5 3   6 2  10 1
 10 3  11 2  15 1  15 3  16 2  20 1  20 3  21 1  21 2
 22 1  22 2  23 1  23 2  24 1  24 2  25 1  25 2  25 3
  0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0
  0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0
  0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0
 0|NSSV
 1.0E7 1.0E7 0.25 0.4E7 0.4E7 0.4E7 1.0|E1,E2,ANU12,G12, etc.
 1.0   0.0   0.0|F0, FX, FY

Example 13.4.7: Bending of a simply-supported plate [CPT(C)]
 5    1    0    0|ITYPE,IGRAD,ITEM,NEIGN
 1    4    1    0|IEL, NPE, MESH, NPRNT
 1    1|NX, NY
 0.0  5.0|X0, DX(I)
 0.0  5.0|Y0, DY(I)
12|NSPV
  1 2   1 3   2 1   2 3   3 1   3 2   4 1   4 2
 4 3   1 4   2 4   3 4|ISPV(I,J)

  0.0   0.0   0.0   0.0   0.0   0.0   0.0   0.0
 0.0   0.0   0.0   0.0|VSPV(I)

 0|NSSV
 1.0E7 1.0E7 0.25 0.4E7 0.4E7 0.4E7 1.0|E1,E2,ANU12,G12, etc.
 1.0   0.0   0.0|F0, FX, FY'''),step=11.45))
edit(709,('textsuperscript{2}','textsuperscript{3}'))
block(1214,1216,box('4.13',r'The input data to program \textbf{FEM2D} for transient analysis of a clamped, circular, isotropic plate under uniform load.',data('''Example 13.4.8: Transient analysis of a circular plate (SDT)
 3    1    2    0|ITYPE,IGRAD,ITEM,NEIGN
 2    9    0    0|IEL, NPE, MESH, NPRNT
 5   29|NEM, NNM
 1    5    7    9    2    6    8    4    3|NOD(1,I), I=1,NPE
 5   15   17    7   10   16   12    6   11|NOD(2,I), I=1,NPE
 9    7   17   19    8   12   18   14   13|NOD(3,I), I=1,NPE
15   25   27   17   20   26   22   16   21|NOD(4,I), I=1,NPE
19   17   27   29   18   22   28   24   23|NOD(5,I), I=1,NPE
  0.0000    0.0000   16.5000    0.0000   11.6673   11.6673
  0.0000   16.5      33.0       0.0      30.488    12.6286
 23.3345   23.3345   12.6286   30.488     0.0      33.0
 49.5       0.0      45.732    18.9428   35.0      35.0
 18.9428   45.732     0.0      49.5      66.0       0.0
 60.976    25.2571   46.669    46.669    25.2571   60.976
  0.0      66.0      83.0       0.0      76.682    31.7627
 58.6898   58.6898   31.7627   76.682     0.0      83.0
100.0       0.0      92.388    38.2683   70.7107   70.7107
 38.2683   92.388     0.0     100.0         GLXY(I,J)
27|NSPV
  1 2    1 3    2 3    4 2    5 3    9 2   10 3   14 2   15 3
 19 2   20 3   24 2   25 1   25 2   25 3   26 1   26 2   26 3
 27 1   27 2   27 3   28 1   28 2   28 3   29 1   29 2   29 3
  0.0    0.0    0.0    0.0    0.0    0.0    0.0    0.0    0.0
  0.0    0.0    0.0    0.0    0.0    0.0    0.0    0.0    0.0
  0.0    0.0    0.0    0.0    0.0    0.0    0.0    0.0    0.0
 0|NSSV
  1.0E2 1.0E2 0.3 0.3845E2 0.3845E2 0.3845E2 20.0  E1,E2, etc.
 1.0    0.0    0.0|F0, FX, FY
10.0    0.0    0.0|C0, CX, CY
200   201     10   0|NTIME,NSTP,INTVL,INTIAL
 2.5    0.5    0.5    1.0E-03|DT, ALFA, GAMA, EPSLN''',45),step=11.2)+r'''
\section{Summary}
A description of finite element computer program \textbf{FEM2D} and its application to problems discussed in Chapters~8--12 have been presented. The program can be used to analyze two-dimensional field problems and problems of plane elasticity, two-dimensional flows of viscous incompressible fluids, and plate bending. It allows static, eigenvalue, and time-dependent analyses. Linear and quadratic, and triangular and rectangular elements can be used. The program \textbf{FEM2D} is a true reflection of the theory presented in Chapters~8--12, and it can be extended to analyze other field problems with appropriate modifications.''')
pages[710]='\\clearpage\n'+pages[710]
for j in (7,8):
 edit(710,(r'\bookfig{13.5.'+str(j)+'}',r'\hypertarget{fig.13.4.'+str(j)+r'}{}\bookfig{13.5.'+str(j)+'}'))
pages[710]+='\\clearpage\n'
for i in range(711,716):
 def probs(s):
  if i==711:s=s.replace(r'\begin{enumerate}','').replace(r'\end{enumerate}','')
  s=re.sub(r'(?m)^(?:\\item )?(13\.\d+(?:--13\.\d+)?) ',r'\\problem{\1} ',s)
  s=re.sub(r'(?m)^Figure P(13\.\d+)$',r'\\bookfig{P\1}{}',s)
  return s
 page(i,probs)
edit(713,('v_i','v_x'))
for i in [715,716]:
 page(i,lambda s:s.replace(r'\begin{enumerate}',r'\begin{enumerate}[resume]').replace(r'\topic{Fluid Mechanics}'+'\n'+r'\begin{enumerate}[resume]',r'\topic{Fluid Mechanics}'+'\n'+r'\begin{enumerate}').replace('Bathé','Bathe'))
edit(715,(r'\topic{Fluid Mechanics}',r'\begingroup\small\topic{Fluid Mechanics}'))
pages[716]+='\\endgroup\n'
edit(712,(r'\rho_s c_p',r'\rho\,c_p'))
edit(714,('$(a) 2','(a) $2'),('$(b) 4','(b) $4'))
page(710,lambda s:re.sub(r'\\hypertarget\{fig.13.4.(\d)\}\{\}\\bookfig\{13.5.\d\}\{(.+?)\}\n',r'\\begin{figure}[H]\\centering\\hypertarget{fig.13.4.\1}{}\\input{figures/fig-13.5.\1}\\figcap{13.5.\1}{\2}\\end{figure}\n',s))
for i in list(pages):
 if i>716:del pages[i]
from finalize import finish
finish()
