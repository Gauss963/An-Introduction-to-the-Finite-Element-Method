from pathlib import Path
def save(k,s,opts=''):
 Path(f'figures/fig-P8.{k}.tex').write_text(r'\begin{tikzpicture}[font=\small'+opts+']\n'+s.strip()+'\n\\end{tikzpicture}\n')
axes=r'''\draw[axis] (0,0)--(5.7,0) node[right]{$x$};
\draw[axis] (0,0)--(0,4.8) node[left]{$y$};'''
save(4,axes+r'''
\draw[profile,fill=Light] (1,1)--(4,1.5)--(2.5,4)--cycle;
\foreach \x/\y/\i/\p in {1/1/1/left,4/1.5/2/right,2.5/4/3/above}
 \node[joint,label=\p:{$(\x,\y)$}] at (\x,\y){};
\node at (1.35,1.3){1};\node at (3.58,1.66){2};\node at (2.5,3.55){3};
\node at (2.75,-.57){(a)};
\begin{scope}[xshift=7.9cm]
'''+axes+r'''
\draw[profile,fill=Light] (1,1) rectangle (4.5,3.5);
\foreach \x/\y/\i/\p/\a in {1/1/1/left/above right,4.5/1/2/right/above left,4.5/3.5/3/above/below left,1/3.5/4/above/below right}
 \node[joint,label=\p:{$(\x,\y)$},label=\a:\i] at (\x,\y){};
\node at (2.75,-.57){(b)};
\end{scope}''')
save(6,axes.replace('4.8','3.7')+r'''
\draw[profile,fill=Light] (1,.8)--(3.8,.8)--(1,3.6)--cycle;
\node[joint,label=left:10,label=below:{(3.5,1)},label=above right:1] at (1,.8){};
\node[joint,label=right:12,label=below:{(4,1)}] at (3.8,.8){};
\node[joint,label=left:11,label=above:{(3.5,1.5)}] at (1,3.6){};
\node at (3.12,1.02){2};\node at (1.2,3){3};''')
save(7,r'''\foreach \x/\p in {0/a,7/b}{
\begin{scope}[xshift=\x cm]
\draw[axis] (0,0)--(4.65,0) node[right]{$x$};
\draw[axis] (0,0)--(0,4.35) node[left]{$y$};
\draw[Guide] (0,-.12)--(0,-.58) (3.2,-.12)--(3.2,-.58) (3.32,0)--(3.78,0) (3.32,3.2)--(3.78,3.2);
\draw[measure] (0,-.39)--(3.2,-.39) node[midway,below]{0.5} (3.59,0)--(3.59,3.2) node[midway,right]{0.5};
\node at (1.6,-1.2){(\p)};
\ifnum\x=0
 \draw[profile,fill=Light] (0,0)--(3.2,0)--(3.2,3.2)--cycle;
 \node at (.72,.22){1};\node at (2.98,2.51){3};
\else
 \draw[profile,fill=Light] (0,0) rectangle (3.2,3.2);
 \node[joint,label=below right:4] at (0,3.2){};
 \node at (.25,.26){1};\node at (2.95,2.94){3};
\fi
\node at (2.95,.26){2};
\foreach \p in {(0,0),(3.2,0),(3.2,3.2)}\node[joint] at \p{};
\end{scope}}''')
save(9,r'''\foreach \x/\p in {0/a,7.3/b}{
\begin{scope}[xshift=\x cm]
\draw[profile,fill=Light] (0,0) rectangle (4.4,2.9);
\draw[axis] (0,0)--(5.16,0) node[right]{$x$};
\draw[axis] (0,0)--(0,3.65) node[left]{$y$};
\draw[measure] (0,-.51)--(4.4,-.51) node[midway,fill=white]{$a$} (-.52,0)--(-.52,2.9) node[midway,fill=white]{$b$};
\foreach \i in {0,4.4}\draw[Guide] (\i,-.21)--(\i,-.66);
\foreach \i in {0,2.9}\draw[Guide] (-.23,\i)--(-.68,\i);
\foreach \X/\Y/\i/\a in {0/0/1/below left,4.4/0/2/below right,4.4/2.9/3/above,0/2.9/4/above left}
\node[joint,label=\a:\i] at (\X,\Y){};
\ifdim\x pt=0pt
 \foreach \X/\Y/\i in {.24/.23/1,4.16/.23/2,4.16/2.67/3,.24/2.67/4}\node[FieldTeal] at (\X,\Y){\i};
\else
 \draw[mesh] (0,0)--(4.4,2.9);
 \foreach \X/\Y/\i in {.24/2.67/1,.24/.57/2,.84/.21/3,4.16/.23/1,4.16/2.32/2,3.56/2.7/3}\node[FieldTeal] at (\X,\Y){\i};
 \node[member] at (3.05,.93){1};\node[member] at (1.35,1.97){2};
\fi
\node at (2.2,-1.01){(\p)};
\end{scope}}''')
