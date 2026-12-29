from pathlib import Path
def write(n,s):
 Path(f'figures/fig-P9.{n}.tex').write_text('\\begin{tikzpicture}[font=\\footnotesize,inner sep=1.5pt]\n'+s+'\n\\end{tikzpicture}\n')
sq=r'''\draw[profile,fill=Light] (0,0) rectangle (4,4);
\foreach \x/\y/\p/\n in {0/0/above right/1,4/0/above left/2,4/4/below left/3,0/4/below right/4}
 \node[joint,label=\p:\n] at (\x,\y){};'''
ax=r'''\draw[axis] (2,2)--(5.11,2) node[right]{$\xi$};
\draw[axis] (2,2)--(2,5.19) node[left]{$\eta$};
\draw[measure] (-.48,0)--(-.48,4) node[midway,left]{$2$};
\draw[measure] (0,-.48)--(4,-.48) node[midway,below]{$2$};'''
write(2,sq+ax+r'\node[joint,label=below left:5] at (2,2){};')
write(6,sq+ax+r'\node[joint,label=below right:5] at (2,4){};')
mid=r'''\node[joint,label=above:5] at (1,0){};
\node[joint,label=above left:6] at (4,2){};
\node[joint,label=below right:7] at (2,4){};'''
write(13,sq+ax+mid+r'''
\node[joint,label=right:8] at (0,2){};
\draw[measure,ForceRed] (1,-.21)--(2,-.21);
\draw[Guide] (1,-.12)--(1,-.61) (2,.6)--(2,-.21) (1.6,-.21)--(1.23,-1.07) node[left]{$a$};''')
write(19,sq+mid+r'''
\node[joint,label=right:8] at (0,1){};
\draw[axis] (0,4.1)--(0,5.1) node[left]{$y$};
\draw[axis] (4.1,0)--(5.33,0) node[right]{$x$};
\foreach \x/\y/\k in {0/1/0.25,1/4/0.75}{
 \draw[measure] (-.51,\x)--(-.51,\y) node[midway,left]{$\k a$};
 \draw[measure] (\x,-.51)--(\y,-.51) node[midway,below]{$\k a$};}''')
for n,u,w,h,t in [(9,'5~cm','4.55','4.9','6.5,7'),(14,'2~in.','4.31','4.72','a,b')]:
 write(n,r'''\draw[profile,fill=Light] (0,0)--(3.5,0)--(%s,%s)--(0,3.5)--cycle;
\draw[axis] (0,0)--(4.94,0) node[right]{$x$};
\draw[axis] (0,0)--(0,5.21) node[left]{$y$};
\draw[measure] (-.53,0)--(-.53,3.5) node[midway,left]{%s};
\draw[measure] (0,-.53)--(3.5,-.53) node[midway,below]{%s};
\node[joint,label=above right:1] at (0,0){};
\node[joint,label=above left:2] at (3.5,0){};
\node[joint,label=below left:3,label=right:{$(%s)$}] at (%s,%s){};
\node[joint,label=below right:4] at (0,3.5){};'''%(w,h,u,u,t,w,h))
for n,b,t,h,u,scale in [(10,6,10,6,'cm',.454),(18,4,6,4,'in.',.921)]:
 m=b+.5
 y=h/4
 f=lambda z:'%g'%z
 fig=r'''\begin{scope}[scale=%g]
\draw[profile,fill=Light] (0,0)--(%g,0) .. controls (%g,%g) and (%g,%g) .. (%g,%g)
 .. controls (%g,%g) and (%g,%g) .. (%g,%g)--(0,%g)--cycle;
\draw[axis] (0,0)--(%g,0) node[right]{$x$};
\draw[axis] (0,0)--(0,%g) node[left]{$y$};'''%(scale,b,b,.25*y,m-.2,.66*y,m,y,m+.4,1.68*y,t-.33*(t-b),h*.9,t,h,h,b+3,h+1.85)
 for x,z,k,pos in [(0,0,1,'above right'),(b/2,0,2,'above'),(b,0,3,'above left'),(0,h/2,4,'right'),(m,y,5,'left'),(0,h,6,'below right'),(t/2,h,7,'below'),(t,h,8,'below')]:
  if n==18:k=[1,5,2,8,6,4,7,3][k-1]
  fig+=r'\node[joint,label=%s:%d] at (%g,%g){};'%(pos,k,x,z)+'\n'
 if n==18:fig+=r'\node[joint,label=left:9] at (2.35,2){};'
 for a in (0,1):
  for w,zz,anchor in [(b,-.46/scale,'below'),(t,h+.46/scale,'above')]:
   fig+=r'\draw[measure] (%g,%g)--(%g,%g) node[midway,%s]{%g~%s};'%(a*w/2,zz,(a+1)*w/2,zz,anchor,w/2,u)+'\n'
  fig+=r'\draw[measure] (%g,%g)--(%g,%g) node[midway,left]{%g~%s};'%(-.46/scale,a*h/2,-.46/scale,(a+1)*h/2,h/2,u)+'\n'
 fig+=r'''\draw[measure] (%g,0)--(%g,%g) node[midway,right]{%g~%s};
\draw[Guide] (%g,%g)--(%g,%g) (%g,0)--(%g,%g) (%g,0)--(%g,%g);
\draw[load] (%g,%g) node[right]{0.5~%s}--(%g,%g);
\draw[axis] (%g,%g)--(%g,%g);
\end{scope}'''%(m+.48/scale,m+.48/scale,y,y,u,m,y,m+.62/scale,y,b,b,-.7/scale,m,m,-.7/scale,m+.74/scale,-.99/scale,u,m,-.46/scale,b-.58/scale,-.46/scale,b,-.46/scale)
 write(n,fig)
