from pathlib import Path
def save(k,s):
 Path(f'figures/fig-P8.{k}.tex').write_text(r'\begin{tikzpicture}[font=\small]'+'\n'+s.strip()+'\n\\end{tikzpicture}\n')
def grid(n,h):
 return fr'''\draw[profile,fill=Light] (0,0) rectangle ({h},{h});
\draw[mesh,step={h/n}] (0,0) grid ({h},{h});
\draw[axis] (0,0)--({h+1.25},0) node[right]{{$x$}};
\draw[axis] (0,0)--(0,{h+.96}) node[left]{{$y$}};
'''
for k in [30,31]:
 s=grid(2,3.5)+r'''\foreach \x/\y/\i in {0/0/1,1/0/2,2/0/3,0/1/4,1/1/5,2/1/6,0/2/7,1/2/8,2/2/9}{
\node[joint] at (1.75*\x,1.75*\y){};
\node[above left,inner sep=2pt] at (1.75*\x,1.75*\y){\i};}
\foreach \n in {0,1,2}\node[dot,inner sep=1.9pt] at (3.5,1.75*\n){};
\node[font=\scriptsize] at (.19,.21){1};
\foreach \x/\y/\i in {.875/.875/1,2.625/.875/2,.875/2.625/3,2.625/2.625/4}
\node[member] at (\x,\y){\i};
\draw[Guide] (0,-.13)--(0,-.61) (3.5,-.13)--(3.5,-.61) (3.63,3.5)--(4.08,3.5);
\draw[measure] (0,-.42)--(3.5,-.42) node[midway,below]{$2a$}
 (3.9,0)--(3.9,3.5) node[pos=.32,right]{$2a$};
\draw[Guide] (0,2.75)--(-.68,2.38) node[left,align=center]{@l}
 (.95,3.5)--(1.24,4.16) node[above,xshift=6mm]{@t}
 (3.5,2.34)--(4.45,2.94) node[right,align=left]{Prescribed\\temperature@r}
 (2.82,0)--(2.42,-1.02) node[below]{@b};
\node[anchor=west,align=left,font=\footnotesize] at (4.72,1.4){@params};'''
 if k==30:
  s=s.replace('@l',r'Heat supply,\\$q_0$ (W/m$^2$)').replace('@t',r'Convection $\beta,T_\infty$').replace('@r',', $T_0$').replace('@b','Insulated').replace('@params',r'''$k=30\,\mathrm{W/(m\cdot{}^\circ C)},\ \beta=60\,\mathrm{W/(m^2\cdot{}^\circ C)}$\\[3pt]
$T_\infty=0^\circ\mathrm C,\ T_0=100^\circ\mathrm C,\ a=1$ cm\\[3pt]
$q_0=2\times10^5\,\mathrm{W/m^2},\ g_0=10^7\,\mathrm{W/m^3}$''')
 else:
  s=s.replace('@l',r'Convection\\$\beta,T_\infty$').replace('@t','Insulated').replace('@r','').replace('@b','Prescribed temperature').replace('@params',r'''$k=5\,\mathrm{W/(m\cdot{}^\circ C)},\ \beta=28\,\mathrm{W/(m^2\cdot{}^\circ C)}$\\[3pt]
$T_\infty=0^\circ\mathrm C,\ T_3=T_6=T_9=40^\circ\mathrm C,$\\[3pt]
$T_1=T_2=10^\circ\mathrm C,\ a=0.15$ m''')+r'''
\foreach \x in {0,1.75}\node[dot,inner sep=1.9pt] at (\x,0){};'''
 save(k,s)
for k,n,h in [(32,3,4.8),(34,4,5.6)]:
 s=grid(n,h)
 for j in range(n+1):
  for i in range(n+1):
   p=j*(n+1)+1+i
   x,y=round(i*h/n,2),round(j*h/n,2)
   if k==32 and p in [6,7,10,11] or k==34 and p in [13,16,19]:s+=fr'\node[joint] at ({x},{y}){{}};'+'\n'
   elif k==34:s+=fr'\node[dot,inner sep=1pt] at ({x},{y}){{}};'+'\n'
   if k==32 and p in [1,2,3,4,5,8,9,12,13,16] or k==34 and (i in [0,n] or j==0 or p==13):
    pos=('below right' if p==13 else 'above right' if i==0 else 'above left') if k==32 else ('right' if i==n else 'above left' if p==13 else 'above right')
    s+=fr'\node[{pos},inner sep=2pt,font=\scriptsize] at ({x},{y}){{{p}}};'+'\n'
   if j<n and i<n and j*n+i+1 in ([1,2,3,4,9] if k==32 else [1,4,5,8,16]):
    s+=fr'\node[member] at ({x+h/n/2:.3f},{y+h/n/2:.3f}){{{j*n+i+1}}};'+'\n'
 d='1 m' if k==32 else '$4a$'
 s+=fr'''\draw[Guide] (-.14,0)--(-.69,0) (-.14,{h})--(-.69,{h}) (0,-.12)--(0,-.67) ({h},-.12)--({h},-.67);
\draw[measure] (-.5,0)--(-.5,{h}) node[pos=.78,left]{{{d}}}
 (0,-.48)--({h},-.48) node[pos=.27,below]{{{d}}};
'''
 if k==32:s+=r'''\draw[Guide] (0,3.51)--(-1.33,2.57) node[left]{$T=150^\circ\mathrm C$}
 (4.8,2.55)--(5.47,1.88) node[right]{$T=50^\circ\mathrm C$}
 (.59,4.8)--(1.29,5.36) node[right]{$T=0^\circ\mathrm C$}
 (2,0)--(2.95,-.94) node[right]{$T=250^\circ\mathrm C$};
\node[align=left,anchor=west] at (5.82,4.22){$k=10\,\mathrm{W/(m\cdot{}^\circ C)}$\\[4pt]$g_0=0\,\mathrm{W/m^3}$};'''
 else:s+=r'''\draw[Guide] (0,3.96)--(-1.07,3.16) node[left]{Insulated}
 (5.6,2.4)--(6.36,1.78) node[right]{$T=0^\circ\mathrm C$}
 (.57,5.6)--(1.12,6.37) node[right]{$T=T_0\cos\dfrac{\pi x}{8a}$}
 (2.19,0)--(3.08,-.91) node[right]{$T=0^\circ\mathrm C$};
\node[align=left,anchor=west] at (6.86,4.64){$k=25\,\mathrm{W/(m\cdot{}^\circ C)},\ g_0=0\,\mathrm{W/m^3}$\\[4pt]$a=1$ m, $T_0=100^\circ\mathrm C$};'''
 save(k,s)
