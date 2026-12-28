from pathlib import Path
def fig(n,t,font='footnotesize'):
 Path(f'figures/fig-P5.{n}.tex').write_text(r'\begin{tikzpicture}[font=\%s]'%font+'\n'+t.strip()+'\n'+r'\end{tikzpicture}'+'\n')
def wall(x,side=1):
 return fr'''\path[support] ({x},-.49) rectangle ({x+side*.3:.3f},.49);
\draw[thick] ({x},-.49)--({x},.49);
'''
def beam(a=0,b=6,t=.13):
 return fr'\draw[profile,fill=Light] ({a},-{t}) rectangle ({b},{t});'+'\n'
def pin(x,roller=False,t=.13):
 return fr'\pic at ({x},-{t}){{'+('roller' if roller else 'pinned')+'};\n'
def dim(a,b,txt,y=-1):
 return fr'''\draw[Guide] ({a},{y-.19})--++(0,.4) ({b},{y-.19})--++(0,.4);
\draw[measure] ({a},{y})--({b},{y}) node[midway,fill=white,inner sep=1.35pt]{{{txt}}};
'''
def load(a,b,y=1.34,t=.13,n=8):
 return fr'''\draw[ForceRed] ({a},{y})--({b},{y});
\foreach \j in {{0,...,{n}}}\draw[load] ({{{a}+({b}-{a})*\j/{n}}},{y})--++(0,-{y-t:.4f});
'''
def spring(x,t=.13):
 return fr'''\draw[FieldTeal,thick] ({x},-{t})--({x},-.32) decorate[decoration={{zigzag,segment length=1.4mm,amplitude=1.25mm}}]{{--({x},-.93)}}--({x},-1.11);
\draw[Ink,thick] ({x}-.39,-1.11)--++(.78,0);
\path[support] ({x}-.39,-1.11) rectangle ++(.78,-.2);
'''
