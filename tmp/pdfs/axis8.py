from pathlib import Path
for k in (9,11):
 s=r'''\begin{tikzpicture}[font=\small]
\draw[axis] (0,0)--(8.36,0) node[right]{$x$};
\draw[axis] (0,0)--(0,4.68) node[left]{$y$};
\draw[profile,fill=Light] (0,0) rectangle (6.4,3.2);
\draw[profile,fill=BodyBlue!18] (6.4,0) circle(1.6);
\foreach \a/\x/\y/\p in {A/0/0/below left,B/4.8/0/below left,C/6.4/1.6/above right,D/6.4/3.2/above,E/0/3.2/left}
 \node[\p] at (\x,\y){\a};
\draw[Guide] (7.49,1.17)--(7.94,1.78) node[right,align=left]{Rigid\\cylinder};
\foreach \i in {0,...,7}\draw[load] (-4.84,3.2*\i/7)--++(.87,0);
\draw[ForceRed] (-4.84,0)--(-4.84,3.2) (-3.97,0)--(-3.97,3.2);
\draw[Guide] (-4.84,1.21)--(-5.19,.95) node[left]{$U_0$};
'''
 if k==9:
  s+=r'''\node at (-3.44,1.6){$\Leftrightarrow$};
\draw[ForceRed] (-2.89,3.2)--(-2.89,0)--(-2.02,3.2);
\foreach \i in {1,...,7}\draw[ForceRed,-{Stealth[length=1.25mm]}] (-2.89,3.2*\i/7)--++(.87*\i/7,0);
\draw[Guide] (-2.5,1.44)--(-1.65,.97) (0,1.44)--(-.95,.97)
 (-1.28,.77) node{$\psi=yU_0$}
 (2,3.2)--(2.7,3.86) node[right]{$\psi=2U_0$}
 (6.4,2.48)--(6.99,3.01) node[right]{$\dfrac{\partial\psi}{\partial x}=0$}
 (1.77,0)--(2.17,-.84) node[right] (a) {$\psi=0$};
'''
 else:
  s+=r'''\draw[Guide] (0,1.46)--(-.54,1.13) node[left]{$U_0=-\dfrac{\partial\phi}{\partial y}$}
 (2,3.2)--(2.55,3.94) node[right]{$\dfrac{\partial\phi}{\partial y}=0$}
 (6.4,2.48)--(6.99,3.01) node[right]{$\phi=0$}
 (1.77,0)--(1.19,-.85) node[left]{$\dfrac{\partial\phi}{\partial y}=0$};
\node (a) at (3,-.85){$\dfrac{\partial\phi}{\partial n}=0$};
'''
 s+=r'''\draw[Guide,-Stealth] (a.east) .. controls (4.66,-1.22) and (5.44,-.28) .. (5.069,.888);
\end{tikzpicture}
'''
 Path(f'figures/fig-8.5.{k}.tex').write_text(s)
