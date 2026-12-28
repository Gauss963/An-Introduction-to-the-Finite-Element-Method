from pathlib import Path
common=r'''\def\domainshape{(0,0) .. controls (-.08,.45) and (.38,1.08) .. (.91,1.07)
 .. controls (1.97,1.05) and (3.2,1) .. (3.9,.47)
 .. controls (4.82,-.03) and (4.14,-1.23) .. (3.52,-1.24)
 .. controls (3,-1.26) and (2.56,-.83) .. (1.98,-.77)
 .. controls (.9,-.64) and (.08,-.55) .. cycle}
\def\ushape{(0,2.27) .. controls (0,3.34) and (1.2,4.68) .. (2.25,4.18)
 .. controls (3.48,3.66) and (4.39,2.67) .. (4.29,1.49)
 .. controls (4.22,1) and (3.78,.82) .. (3.12,1.03)
 .. controls (2,1.45) and (.04,1.54) .. cycle}
\def\fieldaxes#1{
 \draw[axis] (-1.55,.38)--(-.27,-.68) node[below]{$x$};
 \draw[axis] (-1.55,.38)--(-.42,1.25) node[above]{$y$};
 \draw[axis] (-1.55,.38)--(-1.55,3.4) node[above]{$#1$};
 \draw[guide] (0,0)--(0,2.27) (4.29,-.28)--(4.29,1.49);
 \draw[profile,fill=Light] \domainshape;
 \draw[profile,fill=BodyBlue!19] \ushape;}
\def\gridlines{
 \begin{scope}
 \clip \ushape;
 \foreach \k in {0,1,2}\draw[mesh] (.24+.24*\k,2.52+.45*\k)
 .. controls (1.85,1.90+.5*\k) and (3.62,1.04+.59*\k) .. (4.31-.15*\k,2.57+.44*\k);
 \foreach \i in {0,...,8}
  \draw[mesh] ({1.64+\i*.15},{3.76-.03*\i})
    .. controls ({.66+.33*\i},3.45) and ({.26+.48*\i},{2.97-.09*\i}) .. ({.19+.51*\i},{2.39-1.07*sin(19*\i)});
 \end{scope}
 \draw[Guide] (.39,3.28) to[bend left=14] (-.08,4.04) node[above]{$u(x,y)$};}
'''
tri=r'''\draw[profile,fill=FieldTeal!27] (a)--(b)--(c)--cycle;
\draw[guide] (a)--(A) (b)--(B) (c)--(C);
\draw[ForceRed,thick,fill=white] (A)--(B)--(C)--cycle;
\foreach \pt/\j/\pos in {a/1/below left,b/2/right,c/3/left}
 \fill[Ink] (\pt) circle(1pt) node[\pos,inner sep=1.4pt]{$\j$};
'''
Path('figures/fig-8.2.2.tex').write_text(r'''\begin{tikzpicture}[font=\small]
'''+common+r'''\fieldaxes{u(x,y)}\gridlines
\node at (2,.15){$\Omega$};
\node at (2,-1.66){(a)};
\begin{scope}[shift={(7.8,0)}]
\fieldaxes{u_h(x,y)}
\coordinate (a) at (1.98,-.77);\coordinate (b) at (3.15,.45);\coordinate (c) at (1.59,.79);
\coordinate (A) at (1.98,1.82);\coordinate (B) at (3.15,2.85);\coordinate (C) at (1.59,3.25);
'''+tri+r'''\node at (.71,.16){$\Omega$};
\node[font=\scriptsize] at (2.23,.16){$\Omega_e$};
\node at (1.38,1.39){$u_3^e$};
\node at (2.24,1.07){$u_1^e$};
\node at (3.45,1.72){$u_2^e$};
\draw[Guide] (.26,3.01) to[bend left=13] (-.42,4.35) node[above,xshift=-.74cm]{$u_h^e(x,y)=c_1^e+c_2^ex+c_3^ey$};
\draw[Guide] (2.16,2.74)--(2.89,4.38) node[above,xshift=.15cm]{$u_h^e(x,y)=u_1^e\psi_1^e+u_2^e\psi_2^e+u_3^e\psi_3^e$};
\node at (2,-1.66){(b)};
\end{scope}
\end{tikzpicture}
''')
Path('figures/fig-8.2.5.tex').write_text(r'''\begin{tikzpicture}[font=\small,scale=1.49]
'''+common+r'''\fieldaxes{u(x,y)}\gridlines
\coordinate (a) at (2.6,-.12);\coordinate (b) at (2.81,.48);\coordinate (c) at (2.17,.38);
\coordinate (A) at (2.6,2.23);\coordinate (B) at (2.81,2.87);\coordinate (C) at (2.17,3.03);
\foreach \p/\x/\y in {d/0/0,e/.36/.9,f/1.1/1.06,g/2.17/.99,h/2.81/.88,i/3.49/.68,j/4.22/.18,k/4.27/-.42,l/3.84/-1.16,m/3.16/-1.16,n/2.35/-.85,o/1.65/-.73,p/.95/-.59,q/.18/-.35,r/.82/.07,s/1.58/.34,t/2.01/-.25,u/3.58/.02,v/3.33/-.51}
 \coordinate (\p) at (\x,\y);
\draw[mesh,dashed] (d)--(e)--(f)--(g)--(h)--(i)--(j)--(k)--(l)--(m)--(n)--(o)--(p)--(q)--cycle
 (d)--(r)--(e) (f)--(r)--(q) (p)--(r)--(s)--(f) (s)--(g)--(c)--(s)--(p)--(t)--(o)
 (g)--(b)--(h) (b)--(i)--(u)--(j) (k)--(u)--(b) (l)--(u)--(a)--(v)--(u)
 (l)--(v)--(m) (v)--(n)--(a)--(t)--(n) (c)--(t)--(s);
\foreach \p in {d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v}
 \fill[FieldTeal] (\p) circle(.95pt);
'''+tri+r'''\node at (1.94,1.33){$u_3^e$};
\node at (2.43,1.21){$u_1^e$};
\node at (3.06,1.52){$u_2^e$};
\draw[Guide] (2.49,.27) to[bend left=23] (1.44,-1.4) node[left]{$\Omega_e$};
\draw[Guide] (3.77,.15)--(4.64,.55) node[right,align=left]{Finite element mesh\\of the domain};
\draw[Guide] (2.5,2.73) to[bend right=9] (3.97,4.14) node[above]{$u_h^e(x,y)=u_1^e\psi_1^e+u_2^e\psi_2^e+u_3^e\psi_3^e$};
\end{tikzpicture}
''')
