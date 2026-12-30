"""Figs. 8.5.6 and 8.5.7. x points down the sheet, y to the right."""
from pathlib import Path
import numpy as np

out=Path(__file__).resolve().parents[1]/'figures'
xy=np.array([(375*j,250*i+62.5*j*i if i<=4 else 3000-(8-i)*(500-62.5*j))
             for i in range(9) for j in range(5)])
cells=[]
for i in range(8):
    for j in range(4):
        p=5*i+j
        cells.extend(([p,p+1,p+5],[p+1,p+6,p+5]))
A=np.zeros((45,45))
b=np.zeros(45)
b[20:25]=.24*np.hypot(250,375)*np.array([.5,1,1,1,.5])
maps=[]
for t in cells:
    M=np.column_stack((np.ones(3),xy[t]))
    G=np.linalg.inv(M)
    maps.append(G)
    A[np.ix_(t,t)]+=abs(np.linalg.det(M))/2*G[1:].T@np.diag([20,40])@G[1:]
for e,x,y,q in [(21,830,1000,1200),(43,600,1900,2400)]:
    t=cells[e-1]
    weights=np.array([1,x,y])@maps[e-1]
    assert min(weights)>0
    b[t]-=q*weights
    print('Pump node loads',np.array(t)+1,-q*weights)
u=np.full(45,200.)
u[5:40]+=np.linalg.solve(A[5:40,5:40], b[5:40])
print('Heads by column',u.reshape(9,5).round(3))
assert u.argmin()+1==28
assert np.max(np.abs((A@u-b)[5:40]))<1e-9
def pos(v,scale=13):
    x,y=v
    return f'({y*scale/3000:.5f},{-x*scale/3000:.5f})'
def grid(s,scale,style):
    for i in range(9):
        s(fr'\draw[{style}] '+ '--'.join(pos(p,scale) for p in xy[5*i:5*i+5])+';')
    for i in range(5):
        s(fr'\draw[{style}] '+pos(xy[i],scale)+'--'+pos(xy[40+i],scale)+';')
    for t in cells[::2]:
        s(fr'\draw[{style}] '+pos(xy[t[1]],scale)+'--'+pos(xy[t[2]],scale)+';')
    s(fr'\draw[profile] (0,0) rectangle ({scale},{-scale/2});')
def forces():
    body=[]
    s=body.append
    s(r'\begin{tikzpicture}[font=\small]')
    scale=12.4
    grid(s,scale,'mesh')
    s(r'\draw[BodyBlue,very thick] '+pos(xy[20],scale)+'--'+pos(xy[24],scale)+';')
    for i,p in enumerate(xy):
        anch='left' if i<5 else 'above' if i%5==0 else 'below' if i%5==4 else 'right' if i>=40 else 'above left' if i+1 in (13,14,18) else None
        lab=r',label={ [font=\scriptsize]'+anch+':'+str(i+1)+'}' if anch else ''
        if i==20: lab=lab.replace(']above:',']above left:')
        if i==25: lab=lab.replace(']above:',']above right:')
        s(r'\node[joint,inner sep=1pt'+lab+'] at '+pos(p,scale)+'{};')
    for e in (1,2,3,4,5,6,7,8,9,10,15,16,17,18,21,23,24,25,26,28,30,31,32,33,34,35,37,39,41,43,47,49,55,57,58,63,64):
        P=xy[cells[e-1]].mean(0)
        if e==21:P+= [17,-59]
        if e==43:P+= [-37,0]
        s(r'\node[member,font=\fontsize{7}{7}\selectfont,inner sep=.8pt,minimum size=3.4mm] at '+pos(P,scale)+f'{{{e}}};')
    for p in [(830,1000),(600,1900)]:
        s(r'\fill[ForceRed] '+pos(p,scale)+' circle(2pt);')
    s(r'''\draw[axis] (12.4,0)--(13.56,0) node[right]{$y$};
\draw[axis] (0,-6.2)--(0,-7.56) node[below]{$x$};
\draw[Guide] (0,0)--(0,1.3) (4.133,0)--(4.133,1.3) (12.4,-6.72)--(12.4,-7.32) (12.57,-6.2)--(13.67,-6.2);
\draw[measure] (0,.96)--(4.133,.96) node[midway,fill=white]{1000 m};
\draw[measure] (0,-7.11)--(12.4,-7.11) node[pos=.34,fill=white]{3000 m};
\draw[measure] (13.39,0)--(13.39,-6.2) node[midway,fill=white,rotate=90]{1500 m};
\foreach \i in {0,...,3}{
 \draw[Guide] ({5.17+2.066*\i},0)--({7.25+.8*\i},1.33)
 ({8.78+1.033*\i},-6.2)--({9.62+.45*\i},-7.8);}
\node[fill=white] at (8.3,1.33){500 m};
\node[fill=white] at (10.31,-7.8){250 m};
\node at (-.98,-3.1){(a)};
\begin{scope}[shift={(0,-10)}]
\draw[axis] (0,0)--(6.93,0) node[right]{$s$};
\draw[ForceRed] (0,.89)--(6.4,.89);
\foreach \i in {0,...,8}\draw[load] (.8*\i,0)--++(0,.89);
\draw[Guide] (0,.98)--(0,1.43) (1.6,.98)--(1.6,1.43)
 (3.3,.89)--(3.95,1.52) node[right]{$q_0=0.24$ m$^3$/day/m$^2$};
\draw[measure] (0,1.36)--(1.6,1.36) node[midway,above]{$h=450.694$ m};
\draw[profile] (0,-2.23)--(6.4,-2.23);
\foreach \i/\t in {0/{\frac12},1/{},2/{},3/{},4/{\frac12}}{
\pgfmathtruncatemacro{\n}{21+\i}
\draw[load] (1.6*\i,-2.23)--++(0,.84) node[above]{$\t q_0 h$};
\foreach \y in {0,-2.23}\node[joint,label=below:\n] at (1.6*\i,\y){};}
\node at (3.2,-3.16){(b)};
\end{scope}
\begin{scope}[shift={(9.73,-9.43)}]
\draw[axis] (0,0)--(3.5,0) node[right]{$\bar y$};
\draw[axis] (0,0)--(0,-3.52) node[below]{$\bar x$};
\draw[profile,fill=Light] (0,0)--(1,-3)--(3,0)--cycle;
\foreach \x/\y/\i/\p in {0/0/13/above left,1/-3/14/left,3/0/18/below right}\node[joint,label=\p:\i] at (\x,\y){};
\node at (.31,-.23){1};\node at (1.1,-2.44){2};\node at (2.48,-.23){3};
\node[above] at (3,0){$(0,375)$};
\node[below] at (1.23,-3.07){$(375,125)$};
\node[member] at (1.27,-1.69){21};
\draw[guide] (0,-.64)--(2,-.64)--(2,0);
\fill[ForceRed] (2,-.64) circle(2pt);
\draw[measure] (1.38,0)--(1.38,-.64);
\draw[measure] (0,-1.06)--(2,-1.06);
\draw[Guide] (1.38,-.31)--(-.39,-.7) node[left]{80 m} (2,-.64)--(2,-1.19)
 (.61,-1.06)--(-.39,-1.69) node[left]{250 m};
\node[right,align=left] at (2.22,-2.08){$\bar x=x-750$\\$\bar y=y-750$};
\node at (1,-4.02){(c)};
\end{scope}
\end{tikzpicture}''')
    (out/'fig-8.5.6.tex').write_text('\n'.join(body)+'\n')
forces()

def solution():
    body=[]
    s=body.append
    s(r'\begin{tikzpicture}[font=\small]')
    for part in 'ab':
        s(r'\begin{scope}[yshift='+('0' if part=='a' else '-7.88')+'cm]')
        grid(s,13,'Guide!50,dashed,thin')
        if part=='a':
            for level in range(165,200,5):
                segments=[]
                for t in cells:
                    ends=[]
                    for i,j in zip(t,t[1:]+t[:1]):
                        if (u[i]-level)*(u[j]-level)<0:
                            ends.append(xy[i]+(xy[j]-xy[i])*(level-u[i])/(u[j]-u[i]))
                    if len(ends)==2:
                        segments.append(ends)
                color=f'BodyBlue!{(level-160)*2+22}!FieldTeal'
                if level<=165: color='ForceRed'
                for p,q in segments:
                    s(fr'\draw[thick,{color}] '+pos(p)+'--'+pos(q)+';')
                if level==160: continue
                locations=[(600,1700)] if level==165 else [( avg,1380) for avg in (440,990)] if level==170 else [(530,940),(1050,1520)] if level==175 else [(600,700),(510,2470)] if level==180 else [(440,580),(540,2580)] if level==185 else [(550,300),(450,2770)] if level==190 else [(700,155),(680,2850)]
                for loc in locations:
                    p,q=min(segments,key=lambda ab:np.linalg.norm(np.mean(ab,axis=0)-loc)-.34*np.linalg.norm(ab[0]-ab[1]))
                    a=np.degrees(np.arctan2(p[0]-q[0],q[1]-p[1]))
                    s(fr'\node[rotate={(a+90)%180-90:.1f},inner sep=.6pt,fill=white,text={color},font=\scriptsize] at '+pos((p+q)/2)+f'{{{level}}};')
        else:
            for G,t in zip(maps,cells):
                v=-G[1:]@u[t]
                c=xy[t].mean(0)
                a=1850*v
                s(r'\draw[FieldTeal,semithick,-{Stealth[length=1.3mm]}] '+pos(c-a)+'--'+pos(c+a)+';')
        s(r'\node at (6.5,-6.96){('+part+r')};\end{scope}')
    s(r'\end{tikzpicture}')
    (out/'fig-8.5.7.tex').write_text('\n'.join(body)+'\n')
solution()
