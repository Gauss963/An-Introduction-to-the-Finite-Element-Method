from pathlib import Path
import re
def txt(i):
 return Path('tmp/pdfs/layer/%03d.txt'%i).read_text().partition('\n')[-1].strip()
def fmt(s):
 return s.replace('-\n','').replace('&',r'\&').replace('J.N. Reddy',r'\textbf{J. N. Reddy}').replace('trom','from')
s=fmt(txt(3)).replace('\nProfessor Reddy','\n\nProfessor Reddy')
for name in '''Oscar S. Wyatt Endowed Chair
Walter L. Huber Civil Engineering Research Prize
Worcester Reed Warner Medal
Charles Russ Richards Memorial Award
Melvin R. Lohmann Medal
Archie Higdon Distinguished Educator Award
Nathan M. Newmark Medal
Excellence in the Field of Composites Award
ASC Outstanding Research Award
Faculty Distinguished Achievement Award for Research
Bush Excellence Award for Faculty in International Research
Computational Structural Mechanics Award
Mechanics of Advanced Materials and Structures
International Journal of Computational Methods in Engineering Science and Mechanics
International Journal of Structural Stability and Dynamics'''.splitlines():
 s=re.sub(name.replace(' ',r'\s+'),lambda m:r'\emph{'+m[0]+'}',s)
f=Path('publication.tex')
f.write_text(f.read_text().split('\\chapter*{About the Author}')[0]+'\\chapter*{About the Author}\n'+s+'\n')
t=fmt(txt(11)).split('\nxv')[0].replace('Chapters |','Chapters 1').replace('FEM1ID and FEM2D',r'\textbf{FEM1D} and \textbf{FEM2D}').replace('phenomena, It','phenomena. It')
for start in ['This edition of','Another change in','Most people','The author has']:t=t.replace('\n'+start,'\n\n'+start)
u=txt(12).splitlines()
Path('preface.tex').write_text('% Source PDF 11\n\\frontchapter{Preface}\n'+t+'\n% Source PDF 12\n'+'\n'.join(u[:2])+'\n\\begin{flushleft}\n'+('\\\\\n'.join(u[2:13])).replace('H.N.', 'H. N.')+r'''
\end{flushleft}
\begin{flushright}
\emph{J. N. Reddy}\\
jnreddy@tamu.edu\\[1.2em]
\emph{Tejashwina vadheetamasthu}\\
\emph{(May what we study be well studied)}
\end{flushright}
''')
