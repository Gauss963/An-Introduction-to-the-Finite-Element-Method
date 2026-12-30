from pathlib import Path
p=Path('main.tex')
s=p.read_text().replace(r'\section*{#1}\markright',r'\Needspace{5\baselineskip}\section*{#1}\phantomsection\markright')
p.write_text(s)
for n,tex in [(2,r'\subsection{Variational Formulations}'),(4,r'\subsection{Numerical Examples}'),(5,r'\subsection{Numerical Examples}'),(6,r'\origpage{337}'),(7,r'\origpage{360}'),(8,r'\subsection{Parabolic Equations}'),(14,r'\subsection{Weighted Residual Finite Element Models}'),(14,r'\section{Nonlinear Problems}')]:
 p=Path('chapter%d.tex'%n)
 s=p.read_text();assert tex in s
 p.write_text(s.replace(tex,(r'\clearpage' if n==6 else r'\Needspace{6\baselineskip}')+'\n'+tex,1))
