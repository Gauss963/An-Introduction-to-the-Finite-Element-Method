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
for i in list(pages):
 if i>700:del pages[i]
from finalize import finish
finish()
