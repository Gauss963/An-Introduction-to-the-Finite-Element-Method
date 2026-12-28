from pathlib import Path
for i in (1,2):
 t=r'''\begin{tikzpicture}[font=\footnotesize]
\def\spring#1#2#3#4#5{
  \pgfmathsetmacro{\midpoint}{(#1+#2)/2}
  \draw[profile] (#1,#3)--(\midpoint-.75,#3)
    --++(.125,-.22)--++(.25,.44)--++(.25,-.44)--++(.25,.44)--++(.25,-.44)--++(.25,.44)--++(.125,-.22)--(#2,#3);
  \node at (\midpoint,#3+#4) {#5};
}
\def\barroller#1#2#3#4{
  \draw[FieldTeal,fill=FieldTeal!10] (#1-.31,#2) rectangle (#1+.31,#3) node[pos=.5] {#4};
  \foreach \y/\s in {#2/-1,#3/1}{
    \foreach \x in {-.2,0,.2} \draw[Ink] (#1+\x,\y+.1*\s) circle(.1);
    \path[support] (#1-.69,\y+.2*\s) rectangle ++(1.38,.24*\s);
    \draw[Ink,thick] (#1-.69,\y+.2*\s)--++(1.38,0);
  }
}
\path[support] (-.37,-.48) rectangle (0,.48);
\draw[Ink,thick] (0,-.48)--(0,.48);
'''
 if i==1:
  t+=r'''\barroller{3.3}{-3.18}{1.28}{}
\barroller{7.02}{-1.29}{1.28}{}
\barroller{10.55}{-3.18}{.87}{}
\spring{0}{2.99}{0}{-.55}{$k_1=60$ lb/in.}
\spring{3.61}{6.71}{.74}{.54}{$k_2=80$ lb/in.}
\spring{3.61}{6.71}{-.74}{-.54}{$k_3=50$ lb/in.}
\spring{3.61}{10.24}{-2.69}{-.54}{$k_4=150$ lb/in.}
\spring{7.33}{10.24}{-.18}{.56}{$k_5=120$ lb/in.}
\spring{10.86}{14.25}{-1.44}{.55}{$k_6=180$ lb/in.}
\path[support] (14.25,-1.91) rectangle ++(.36,.94);
\draw[Ink,thick] (14.25,-1.91)--++(0,.94);
\draw[load] (3.61,0)--(4.92,0) node[right] {100 lb};
\draw[load] (8.93,-1.44) node[below left] {80 lb}--(10.24,-1.44);
'''
 else:
  t+=r'''\node[left] at (-.37,0) {1};
\barroller{3.06}{-2.22}{2.1}{2}
\barroller{6.72}{-1.72}{-.72}{3}
\barroller{9.53}{-1.76}{.49}{4}
\barroller{12.46}{-1.76}{2.1}{5}
\spring{0}{2.75}{0}{-.5}{$k_1$}
\spring{3.37}{9.22}{.24}{.49}{$k_2$}
\spring{3.37}{6.41}{-1.22}{-.51}{$k_3$}
\spring{3.37}{12.15}{1.51}{.51}{$k_4$}
\spring{7.03}{9.22}{-1.22}{.51}{$k_5$}
\spring{9.84}{12.15}{-.31}{.51}{$k_6$}
\draw[load] (12.77,.17)--(14.01,.17) node[right] {$P$};
'''
 Path(f'figures/fig-P4.{i}.tex').write_text(t+'\\end{tikzpicture}\n')
