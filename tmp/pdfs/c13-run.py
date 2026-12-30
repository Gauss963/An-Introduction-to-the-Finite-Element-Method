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
for i in list(pages):
 if i>687:del pages[i]
from finalize import finish
finish()
