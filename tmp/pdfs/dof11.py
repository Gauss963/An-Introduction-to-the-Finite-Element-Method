from pathlib import Path
common=r'''
\fill[Light] (0,0)--(4,0)--(4,2)--(2,4)--(0,4)--cycle;
\draw[profile] (0,0)--(4,0)--(4,2)--(2,4)--(0,4)--cycle;
\path[support] (0,0) rectangle (-.27,4);
\draw[mesh] (0,2)--(4,2) (2,0)--(2,4) (0,0)--(2,2) (2,0)--(4,2) (0,2)--(2,4);
\draw[axis] (4,0)--(5.21,0) node[right]{$x$};
\draw[axis] (0,4)--(0,5.33) node[left]{$y$};
\foreach \x/\y/\i/\pos in {0/0/1/below,2/0/2/below,4/0/3/below,0/2/4/left,2/2/5/{above left},4/2/6/{below right},0/4/7/{above right},2/4/8/{above left}}
{\node[dot] at (\x,\y){};\ifnum\i=4\node[left] at (-.28,2){4};\else\node[\pos] at (\x,\y){\i};\fi}
\foreach \i/\x/\y in {1/1.31/.67,2/.62/1.36,3/3.31/.67,4/2.64/1.35,5/1.36/2.64,6/.62/3.33,7/2.63/2.62}
\node[member,minimum size=13pt] at (\x,\y){\i};
\node[above right] at (2,2){1};\node at (3.44,2.2){2};\node at (2.2,3.49){3};
\draw[Guide] (2,4)--(2.83,4.83) (4,2)--(5.26,3.26);
\draw[axis] (2.66,4.66)--++(.57,-.57) node[right]{$\bar s$};
\draw[Guide] (4,2)--(5.68,2) (4,2)--(5.16,.84);
\draw[measure] (5.45,2) arc (0:-45:1.45) node[midway,left]{$ANGLE$};
'''
normal=r'''
\draw[ForceRed] (2,4)--(4.63,2.63);
\foreach \s in {.2,.4,...,1}\draw[load] ({2+2.63*\s},{4-1.37*\s})--({2+2*\s},{4-2*\s});
\draw[axis] (4.96,2.96)--++(-.56,.56) node[above]{$s$};
\draw[measure] (4.3,1.7)--(4.93,2.33);
\draw[Guide] (4.68,2.58)--(5.06,2.2) (4.63,2.03)--(5.73,2.63) node[right,Ink]{$p_0$};
'''
oblique=r'''
\draw[ForceRed] (2,4)--(4.36,3.06);
\foreach \s in {.2,.4,...,1}\draw[load] ({2+2*\s},{4-2*\s})--({2+2.36*\s},{4-.94*\s});
\draw[Guide] (4,2)--++(71.25:2.29);
\draw[measure] (5.18,3.18) arc (45:71.25:1.669) node[midway,above right]{$\beta$};
\draw[measure] (4.36,1.93)--(4.72,2.99) node[midway,right]{$p_0$};
'''
fig=Path('figures')
d=r'''\begin{tikzpicture}[font=\scriptsize]
'''
for i,t in enumerate([normal,oblique]):
    d+=r'\begin{scope}[shift={(%g,0)}]'%(i*7.55)+common.replace('ANGLE',r'\theta')+t
    d+=r'''
\node at (1.61,5.14){(%s)};
\begin{scope}[shift={(.25,-2.65)}]
\draw[profile] (0,0) node[below,Ink]{3}--(2.77,0) node[below,Ink]{2};
\draw[Guide] (0,-.45)--(0,-.93) (2.77,-.45)--(2.77,-.93) (0,.18)--(0,1.31);
\draw[measure] (0,-.73)--node[fill=white]{$L_{32}$}(2.77,-.73);
\draw[axis] (0,1.11)--(.81,1.11) node[right]{$\bar s$};
\foreach \x in {0,2.77}\node[dot] at (\x,0){};
'''%'ab'[i]
    if not i:d+=r'''
\draw[ForceRed] (0,0)--(2.77,.97);
\foreach \i in {1,...,5}\draw[load] ({2.77*\i/5},{.97*\i/5})--({2.77*\i/5},0);
\draw[measure] (3.22,0)--node[right]{$p_0$}(3.22,.97);
'''
    else:d+=r'''
\draw[ForceRed] (0,0)--(2.27,1.05);
\foreach \i in {1,...,5}\draw[load] ({2.77*\i/5},0)--({2.27*\i/5},{1.05*\i/5});
\draw[Guide] (2.77,1.96)--(2.77,0)--(1.96,1.7) (2.77,0)--(4.19,0) (2.77,0)--(3.86,1.09);
\draw[measure] (3.96,0) arc (0:45:1.19) node[midway,left]{$\theta$};
\draw[measure] (2.77,1.59) arc (90:115.46:1.59) node[midway,above]{$\beta$};
\draw[measure] (3.14,.19)--(2.64,1.24) node[right]{$p_0$};
\draw[load] (5.8,0)--(5.18,1.25) node[above left]{$t(s)$};
\draw[axis,dashed] (5.8,0)--(5.8,1.25) node[above right]{$t_n$};
\draw[axis,dashed] (5.8,0)--(5.18,0) node[left]{$t_s$};
'''
    d+='\\end{scope}\\end{scope}\n'
(fig/'fig-11.5.1.tex').write_text(d+'\\end{tikzpicture}\n')
d=r'''\begin{tikzpicture}[font=\scriptsize]
'''+common.replace('ANGLE','q')+normal+r'''
\foreach \x/\y in {.22/3.68,.22/1.74,1.8/.24,2.21/1.72,3.78/.24}\node at (\x,\y){1};
\node at (2,-1.89){(a)};
\begin{scope}[shift={(7,0)},loc/.style={font=\scriptsize,text=FieldTeal,inner sep=1pt}]
\draw[profile,fill=Light] (0,0)--(0,4)--(4,4)--cycle (2.34,0)--(6.34,0)--(6.34,4)--cycle;
\node[member] at (1.17,2.82){2};\node[member] at (5.16,1.13){1};
\foreach \x/\y/\n/\pos/\d/\dy in {0/0/1/left/{1,2}/-.4,0/4/4/left/{7,8}/.4,4/4/5/right/{9,10}/.4,2.34/0/1/left/{1,2}/-.4,6.34/0/2/right/{3,4}/-.4,6.34/4/5/right/{9,10}/.4}{
\node[joint] at (\x,\y){};
\node[\pos=2pt] at (\x,\y){\n};
\node at (\x,\y+\dy){$(\d)$};}
\foreach \x/\y/\n in {.23/3.69/1,.23/.64/2,3.34/3.75/3,6.11/.27/1,6.09/3.42/2,2.97/.23/3}\node[loc] at (\x,\y){\n};
\foreach \x/\y/\d in {.9/3.69/{1,2},.62/1.35/{3,4},2.63/3.75/{5,6},5.36/.27/{1,2},5.73/2.79/{3,4},3.72/.23/{5,6}}\node[loc] at (\x,\y){$(\d)$};
\draw[Guide] (.23,1.34)--(-.91,-1.02) node[below,FieldTeal]{Element degrees of freedom}
(.77,-.41)--(3.74,-1.1) node[below,Ink,xshift=10pt]{Global degrees of freedom}
(2.97,-.5)--(3.95,-1.1) (6.26,-.63)--(5.47,-1.1);
\node at (3.15,-1.89){(b)};
\end{scope}
\end{tikzpicture}
'''
(fig/'fig-11.6.1.tex').write_text(d)
