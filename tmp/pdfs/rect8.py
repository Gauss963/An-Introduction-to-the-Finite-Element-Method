from pathlib import Path
rect=r'''\draw[axis] (0,0)--(6,0) node[right]{$x$};
\draw[axis] (0,0)--(0,4.2) node[left]{$y$};
\draw[axis] (1.88,1.35)--(5.8,1.35) node[right]{$\bar x$};
\draw[axis] (1.88,1.35)--(1.88,4.1) node[left]{$\bar y$};
\draw[profile,fill=Light] (1.88,1.35) rectangle (4.63,2.99);
\draw[measure] (1.88,.59)--(4.63,.59) node[midway,fill=white,inner sep=2pt]{$a$};
\draw[measure] (.94,1.35)--(.94,2.99) node[midway,fill=white,inner sep=2pt]{$b$};
\draw[Guide] (1.88,.41)--(1.88,.79) (4.63,.41)--(4.63,.79) (.75,1.35)--(1.13,1.35) (.75,2.99)--(1.13,2.99);
\foreach \x/\y/\k/\p in {1.88/1.35/1/below left,4.63/1.35/2/below right,4.63/2.99/3/above right,1.88/2.99/4/above left}
 \node[joint,label={\p:\k}] at (\x,\y){};
'''
Path('figures/fig-8.2.8.tex').write_text(r'''\begin{tikzpicture}[font=\small]
\begin{scope}[shift={(3.33,8.61)}]
'''+rect+r'''\node at (3,-.61){(a)};
\end{scope}
\foreach \i/\sx/\sy/\dx/\dy in {1/1/5.16/-.52/0,2/8/5.16/2.34/-.79,3/1/1.03/5.11/.5,4/8/1.03/1/1.29}{
 \begin{scope}[shift={(\sx,\sy)}]
 \coordinate (A) at (0,0);\coordinate (B) at (2.85,-.79);
 \coordinate (C) at (4.61,.5);\coordinate (D) at (1.76,1.29);
 \draw[profile] (A)--(B)--(C)--(D)--cycle;
 \foreach \k/\P in {1/A,2/B,3/C,4/D}\coordinate (R\k) at ($(\P)+(0,{1.56*(\k==\i)})$);
 \draw[FieldTeal,thick,fill=FieldTeal!18] (R1)--(R2)--(R3)--(R4)--cycle;
 \foreach \t in {.2,.4,.6,.8}{
 \draw[mesh] ($(R1)!\t!(R2)$)--($(R4)!\t!(R3)$) ($(R1)!\t!(R4)$)--($(R2)!\t!(R3)$);}
 \draw[measure] (\dx,\dy)--++(0,1.56) node[midway,left,fill=white,inner sep=1pt]{1};
 \ifcase\i\or
 \draw[guide] (A)--(R1);
 \draw[ForceRed] (2.44,.91)--(3.13,1.93) node[above]{$\psi_1$};
 \or
 \draw[guide] (B)--(R2);
 \draw[ForceRed] (2.74,.7)--(3.39,1.92) node[above]{$\psi_2$};
 \or
 \draw[guide] (C)--(R3);
 \draw[ForceRed] (1.29,.49)--(.74,1.71) node[above]{$\psi_3$};
 \or
 \draw[guide] (A)--(D)--(C) (D)--(R4);
 \draw[ForceRed] (3.06,1.2)--(3.7,2.54) node[above]{$\psi_4$};
 \fi
 \foreach \k/\P/\p in {1/A/below left,2/B/below,3/C/right,4/D/above}{
 \node[joint] at (\P){};
 \ifnum\k=4 \ifnum\i=4\node[below] at (D){4};\else\node[above] at (D){4};\fi
 \else\node[\p] at (\P){\k};\fi}
 \end{scope}}
\node at (6.25,-.64){(b)};
\end{tikzpicture}
''')
Path('figures/fig-8.2.9.tex').write_text(r'''\begin{tikzpicture}[font=\small]
\begin{scope}[shift={(3.95,5.67)}]
\draw[axis] (0,0)--(5.93,0) node[right]{$x$};
\draw[axis] (0,0)--(0,4.31) node[left]{$y$};
\draw[profile,fill=Light] (1.08,1.76)--(3.71,.84)--(2.8,3.49)--cycle;
\foreach \x/\y/\k/\p in {1.08/1.76/1/left,3.71/.84/2/below right,2.8/3.49/3/above,2.395/1.3/4/below,3.255/2.165/5/right,1.94/2.625/6/above left}
 \node[joint,label={\p:\k}] at (\x,\y){};
\node at (2.47,2.04){$\Omega_e$};
\draw[Guide] (3.48,1.54)--(4,1.88) node[right]{$\Gamma_e$};
\node at (3,-.62){(a)};
\end{scope}
\foreach \i/\tx/\p in {8/0/b,9/7.86/c}{
\begin{scope}[shift={(\tx,0)}]
'''+rect+r'''\foreach \x/\y/\k/\dir in {3.255/1.35/5/below,4.63/2.17/6/right,3.255/2.99/7/above,1.88/2.17/8/left}
 \node[joint,label={\dir:\k}] at (\x,\y){};
\ifnum\i=9 \node[joint,label={right:9}] at (3.255,2.17){};
\node at (2.49,2.17){$\Omega_e$};\else\node at (3.255,2.17){$\Omega_e$};\fi
\draw[Guide] (4.63,1.71)--(5.52,2.11) node[right]{$\Gamma_e$};
\node at (3,-.53){(\p)};
\end{scope}}
\end{tikzpicture}
''')
