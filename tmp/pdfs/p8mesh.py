from p8 import save
def net(pts,polys,members=(),ones=(),start=1):
 s=[]
 for p in polys.split():
  p=list(map(int,p.split(',')))
  s.append(r'\draw[profile,fill=Light] '+'--'.join('('+str(pts[i-start][0])+','+str(pts[i-start][1])+')' for i in p)+'--cycle;')
 for i,(x,y,pos,*ls) in enumerate(pts,start):
  s.append(fr'\node[joint,inner sep=1.25pt,label={{[font=\scriptsize]{pos}:{ls[0] if ls else i}}}] at ({x},{y}){{}};')
 for i,(x,y,*n) in enumerate(members,1):
  s.append(fr'\node[member,fill=white,inner sep=1.1pt] at ({x},{y}){{{n[0] if n else i}}};')
 for x,y in ones:s.append(fr'\node[FieldTeal,font=\scriptsize] at ({x},{y}){{1}};')
 return '\n'.join(s)+'\n'
a='above';b='below';l='left';r='right';u='above right';v='above left';w='below right';z='below left'
save(11,net([(0,0,l),(0,2,l),(0,3.75,l),(2.5,0,r),(2.5,2,b),(2.5,3.75,u),(5.45,0,r),(5.45,2,r)],'1,4,5,2 2,5,6,3 5,8,6 7,8,5',[(1.2,1),(1.2,2.9),(3.46,2.58),(4.55,1.4)],[(.2,.21),(.2,2.22),(2.72,2.22),(5.22,.52)])+r'''\node at (2.7,-.78){(a)};
\begin{scope}[xshift=8.1cm]
'''+net([(5.6,0,r),(5.6,1.85,r),(5.6,3.86,r),(4.25,0,z),(4.25,1.85,v),(4.25,3.86,a),(2.25,1.85,z),(2.25,3.86,a),(0,1.85,l),(0,3.86,a)],'2,3,6,5 1,2,5,4 4,5,7 5,6,8,7 7,8,10,9',[(4.95,2.9),(4.95,.96),(3.62,1.29),(3.25,2.92),(1.1,2.9)],[(4.49,2.06),(4.49,.21),(4.04,.5),(2.48,2.06),(.22,2.06)])+r'''\node at (2.8,-.78){(b)};
\end{scope}''')
save(12,net([(5.1,0,r),(3.9,1,z),(5.1,1,r),(0,2,l),(1.35,2,b),(2.7,2,z),(3.9,2,a),(5.1,2,r),(0,3.19,l),(2.7,3.19,l),(5.1,3.19,r),(0,4.38,l),(1.35,4.38,a),(2.7,4.38,a),(3.9,4.38,a),(5.1,4.38,a)],'4,6,14,12 6,8,16,14 1,8,6',[(1.35,3.2),(3.9,3.2),(4.33,1.4)],[(.21,2.21),(2.91,2.21),(4.9,.5)])+net([(7,2.6,b),(8.8,2.6,b),(8.8,4.4,a),(7,4.4,a),(7.9,2.6,b),(8.8,3.5,r),(7.9,4.4,a),(7,3.5,l)],'1,2,3,4')+net([(12,2.6,r),(12,4.4,r),(10.2,4.4,l),(12,3.5,r),(11.1,4.4,a),(11.1,3.5,z)],'1,2,3')+r'\node at (9.5,1.73){Element node numbers};')
save(13,net([(0,0,u),(0,1.5,u),(0,3,u),(0,4,w),(2,0,u),(2,1.5,u),(2,3,u),(2,4,u),(2,5,w),(4,0,v),(4,1.5,v),(4,3,v),(4,4,v),(4,5,v),(4,6,r),(6,0,v),(6,1.5,v),(6,3,a),(8,0,v),(8,1.5,v),(8,3,a)],'1,10,12,4 4,13,15 10,19,21,12',[(1,.75),(1,2.25),(1,3.5),(1.48,4.38),(3,.75),(5,.75,10),(7,.75,12)])+r'''
\draw[mesh] (0,1.5)--(8,1.5) (0,3)--(4,3) (2,0)--(2,5)--(4,5) (6,0)--(6,3);
\foreach \x/\y in {0/1.5,0/3,2/0,2/1.5,2/3,2/4,2/5,4/1.5,4/3,4/5,6/0,6/1.5,6/3,8/1.5}\node[joint,inner sep=1.25pt] at (\x,\y){};
\draw[ForceRed] (-1.32,0)--(-1.32,4) (-.5,5)--(4,6);
\foreach \i in {0,...,8}\draw[load] (-1.32,.5*\i)--(-.07,.5*\i);
\foreach \i in {0,...,7}\draw[load] (.5*\i,4+.25*\i)--(-.5+.5625*\i,5+.125*\i);
\draw[Guide] (-.8,4)--(-1.22,4.42) node[left]{$q_0$} (-.17,4.34)--(-.91,4.93) node[above]{$q_1$};
\foreach \i in {0,2,...,8}\draw[Guide] (\i,-.1)--(\i,-.57);
\foreach \i in {0,2,4,6}\draw[measure] (\i,-.4)--++(2,0) node[midway,below]{2 cm};
\foreach \i in {3,4,5,6}\draw[Guide] (4.53,\i)--(4.94,\i);
\foreach \i in {3,4,5}\draw[measure] (4.8,\i)--++(0,1) node[midway,right]{1 cm};
\foreach \i in {0,1.5,3}\draw[Guide] (8.15,\i)--(8.62,\i);
\foreach \i in {0,1.5}\draw[measure] (8.46,\i)--++(0,1.5) node[midway,right]{1.5 cm};''',',scale=1.04')
save(14,net([(0,0,u),(0,1,r),(0,2,w),(0,2.75,r),(0,3.5,w),(1,0,a),(1,2,b),(1,3.5,b),(2,0,u),(2,1,r),(2,2,w),(2,2.75,r),(2,3.5,w),(3,0,a),(3,2,b),(3,3.5,b),(4,0,v),(4,1,r, ''),(4,2,v),(4,2.75,l,''),(4,3.5,r),(4.5,0,a),(4.5,2,b),(4.5,2.75,r),(5,1,r,''),(5,0,a,''),(5,2,r),(5.7,0,r,''),(5.7,1,r),(6.4,0,r)],'1,9,11,3 3,11,13,5 9,17,19,11 11,19,21,13 17,26,27,19 19,27,21 26,30,27',[(1,1),(1,2.74),(3,1),(3,2.74),(4.5,1),(4.32,2.35),(5.46,.62)])+r'''
\foreach \i in {1,...,7}\draw[load] (.5*\i,3.52)--(.5*\i,{3.5+1.36-.34*abs(4-\i)});
\draw[ForceRed] (0,3.5)--(2,4.86)--(4,3.5);
\draw[Guide] (2,4.27)--(2.82,5.12) node[right]{$q_0$} (0,2.5)--(-1.1,2.24) node[left]{$u=u_0$}
 (4.74,2.34)--(6,2.94) node[right]{$u=u_1$} (1.5,0)--(1.82,-1.08) node[below]{$q_n=0$};
\foreach \i in {0,2,4,5,6.4}\draw[Guide] (\i,-.1)--(\i,-.52);
\foreach \x/\d/\t in {0/2/2,2/2/2,4/1/1,5/1.4/1.4}\draw[measure] (\x,-.36)--++(\d,0) node[midway,below]{\t\ cm};
\foreach \i in {0,2,3.5}\draw[Guide] (-.1,\i)--(-.58,\i);
\draw[measure] (-.42,0)--(-.42,2) node[midway,left]{2 cm} (-.42,2)--(-.42,3.5) node[midway,left]{1.5 cm};''',',scale=1.4')
save(15,r'''\draw[axis] (.3,.4)--(3.6,.4) node[right]{$x$};
\draw[axis] (.3,.4)--(.3,3.42) node[left]{$y$};
\draw[profile,fill=Light] (2,1)--(7,2)--(4,5)--cycle;
\node[joint,label=left:{(2,1)}] at (2,1){};
\node[joint,label=right:{(7,2)}] at (7,2){};
\node[joint,label=above:{(4,5)}] at (4,5){};
\node at (2.37,1.26){1};\node at (6.45,2.07){2};\node at (4.06,4.6){3};
\draw[ForceRed,thick,dashed] (1.72,2.36)--(6.23,4.615);
\draw[Guide] (3,3)--(2.18,3.41) node[left]{(3,3)} (5,4)--(5.9,3.62) node[right]{(5,4)}
 (3,3)--(2.6,3.8);
\draw[axis] (2.68,3.64)--++(.89,.445) node[right]{$s$};
\node[below right] at (3,3){$A$};\node[below] at (4.83,3.9){$B$};''',',scale=1.13')
save(18,r'''\draw[profile] (0,0) rectangle (6,6);
\draw[profile,fill=Light] (3,0) rectangle (6,6);
\draw[mesh] (3,3)--(6,3) (4.5,0)--(4.5,6);
\draw[axis] (6,0)--(7.16,0) node[right]{$x$};
\draw[axis] (0,6)--(0,7.17) node[left]{$y$};
\foreach \x in {3,4.5}\foreach \y in {0,3}{
\draw[mesh] (\x,\y)--++(1.5,3);
\node[font=\scriptsize] at (\x+1.29,\y+.2){1};
\node[font=\scriptsize] at (\x+.21,\y+2.8){1};}
\foreach \x/\y/\t/\p in {3/0/1/below,4.5/0/2/below,6/0/3/below,3/3/4/left,4.5/3/5/above left,6/3/6/right,3/6/7/above,4.5/6/8/above,6/6/9/above}\node[joint,label=\p:\t] at (\x,\y){};
\foreach \x/\y/\t in {4/1/1,3.5/2/2,5.5/1/3,5/2/4,4/4/5,3.5/5/6,5.5/4/7,5/5/8}\node[member] at (\x,\y){\t};
\node at (1.28,3){$-\nabla^2u=0$};
\node at (1.5,.49){$a=b=1$};
\draw[Guide] (0,3)--(-.56,3.7) node[left]{$u=0$} (6,3.45)--(7,4.1) node[right]{$u=0$}
 (1,6)--(1.33,6.58) node[above]{$u(x,b)=u_0(x)$}
 (2.6,0)--(1.94,-.5) node[left]{$u=0$}
 (0,-.14)--(0,-1) (6,-.58)--(6,-1) (6.15,6)--(6.88,6);
\draw[measure] (0,-.85)--(6,-.85) node[midway,below]{$a$} (6.7,0)--(6.7,6) node[midway,right]{$b$};''')
for i,L,R,T,B,F in [(21,r'\dfrac{\partial u}{\partial x}=0',r'\dfrac{\partial u}{\partial x}=0',r'\dfrac{\partial u}{\partial y}+u=2','u=1',0),(23,'u(0,y)=y^2','u(1,y)=1-y','u(x,1)=1-x','u(x,0)=x^2',2)]:
 save(i,r'''\draw[profile,fill=Light] (0,0) rectangle (4,4);
\draw[axis] (4,0)--(5,0) node[right]{$x$};
\draw[axis] (0,4)--(0,5) node[left]{$y$};
\draw[measure] (0,.61)--(4,.61) node[midway,below]{1.0} (3.2,0)--(3.2,4) node[pos=.62,right]{1.0};
\draw[Guide] (0,1.55)--(-.48,2.02) node[left]{$@L$}
 (4,1.55)--(4.38,2.04) node[right]{$@R$}
 (3.47,4)--(3.15,4.68) node[left]{$@T$}
 (1.7,0)--(.94,-.54) node[below]{$@B$};
\node at (1.55,2.1){$-\nabla^2u=@F$};'''.replace('@L',L).replace('@R',R).replace('@T',T).replace('@B',B).replace('@F',str(F)))
