from pathlib import Path
for k in [26,27]:
 s=r'''\begin{tikzpicture}[font=\small]
\begin{scope}[yshift=1.64cm]
\draw[profile,fill=Light] (-1.72,0)--(-1.72,3.44)--(1.72,3.44)--(1.72,0) arc (0:-180:1.72 and .56);
\draw[profile,fill=FieldTeal!13] (0,3.44) ellipse (1.72 and .56);
\draw[guide] (1.72,0) arc(0:180:1.72 and .56);
\draw[axis] (0,0)--(3.27,0) node[right]{$r$};
\draw[axis] (0,0)--(0,4.73) node[left]{$z$};
\draw[Guide] (-1.8,0)--(-2.32,0) (-1.8,3.44)--(-2.32,3.44)
 (-1.72,3.44)--(1.72,3.44) (-.85,3.58)--(-.57,4.22) node[left]{$R_0$}
 (1.1,1.68)--(2.22,2.24) node[above]{$T(R_0,z)=T_0$};
\draw[measure] (-2.18,0)--(-2.18,3.44) node[midway,left]{$L$};
\draw[axis] (0,3.44)--(-1.37,3.73);
\draw[Guide] (-1.13,-.07)--(-2.15,-.62) node[below,align=center]{@bottom\\(bottom)}
 (.45,3.59)--(1.42,4.33) node[above]{@top};
\end{scope}
\begin{scope}[xshift=5.72cm]
\node[anchor=north west,align=left,inner sep=0pt] at (-.63,6.28){$k_r=k_z=k$, constant\\[2pt]
$k=20\,\mathrm{W/(m\cdot{}^\circ C)}$\\[2pt]
$g_0=10^7\,\mathrm{W/m^3}$ (internal heat generation)\\[2pt]
$T_0=100^\circ\mathrm C,\ R_0=0.02$ m@L};'''
 if k==26:s=s.replace('@bottom','Insulated').replace('@top','Insulated (top)').replace('@L','')+r'''
\draw[profile,fill=Light] (0,0) rectangle (4,2);
\foreach \i in {1,2,3}\draw[mesh] (\i,0)--(\i,2);
\draw[axis] (0,0)--(5.1,0) node[right]{$r$};
\draw[axis] (0,0)--(0,2.86) node[left]{$z$};
\foreach \i in {0,...,4}{
\pgfmathtruncatemacro{\a}{\i+1}\pgfmathtruncatemacro{\b}{\i+6}
\ifnum\i=4\def\sty{dot}\else\def\sty{joint}\fi
\node[\sty,label=below:\a] at (\i,0){};
\ifnum\i=0\node[joint,label=left:6] at (0,2){};\else\node[\sty,label=above:\b] at (\i,2){};\fi}
\draw[Guide] (0,-.55)--(0,-1) (4,-.55)--(4,-1) (4.12,2)--(4.58,2);
\draw[measure] (0,-.84)--(4,-.84) node[midway,below]{$R_0$} (4.38,0)--(4.38,2) node[midway,right]{1.0};'''
 else:s=s.replace('@bottom',r'$T(r,0)=T_0$').replace('@top',r'$T(r,L)=T_0$').replace('@L',r', $L=0.04$ m')+r'''
\draw[profile,fill=Light] (0,0) rectangle (2.56,2.56);
\draw[mesh] (1.28,0)--(1.28,2.56) (0,1.28)--(2.56,1.28);
\draw[axis] (0,0)--(3.62,0) node[right]{$r$};
\draw[axis] (0,0)--(0,3.32) node[left]{$z$};
\foreach \x/\y/\p/\t in {0/0/below/1,1/0/below/2,2/0/below/3,0/1/left/4,1/1/above right/5,2/1/right/6,0/2/left/7,1/2/above/8,2/2/above/9}
\node[\p,inner sep=2pt] at (1.28*\x,1.28*\y){\t};
\draw[Guide] (0,-.55)--(0,-1) (2.56,-.55)--(2.56,-1) (2.68,2.56)--(3.37,2.56);
\draw[measure] (0,-.84)--(2.56,-.84) node[midway,below]{$R_0=0.02$ m} (3.2,0)--(3.2,2.56) node[midway,right]{$L/2=0.02$ m};'''
 Path(f'figures/fig-P8.{k}.tex').write_text(s+'\n\\end{scope}\n\\end{tikzpicture}\n')
