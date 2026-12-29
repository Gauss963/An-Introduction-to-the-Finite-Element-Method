"""Figures 9.2.7 and 9.2.9 from (9.2.28) and (9.2.30)."""
from pathlib import Path
from itertools import pairwise
def shape(n,k,x,y):
    if n==9:
        return {1:(x*x-x)*(y*y-y)/4,2:(1-x*x)*(y*y-y)/2,5:(1-x*x)*(1-y*y)}[k]
    return {1:-(1-x)*(1-y)*(1+x+y)/4,2:(1-x*x)*(1-y)/2}[k]
def pt(x,y):return f'({x:.4f},{y:.4f})'
nodes=[(-1,-1),(0,-1),(1,-1),(-1,0),(1,0),(-1,1),(0,1),(1,1)]
def surface(n,k,X,Y):
    rows=[r'\begin{scope}[shift={'+pt(X,Y)+'}]']
    def proj(i,j,z):
        if k==2:return pt(2.12*i+.85*j,-.31*i+.92*j+1.35*z)
        if k==1:return pt(1.25*i+1.7*j,-.57*i+.46*j+1.43*z)
        return pt(1.4*i+1.56*j,-.7*i+.6*j+1.27*z)
    def h(i,j):
        x,y={1:(i,j),2:(-i,j),5:(j,-i)}[k]
        return shape(n,k,x,y)
    def p(i,j):return proj(i,j,h(i,j))
    for u in (-1,-.5,0,.5,1):
        for data in [[(u,-1,-1),(u,1,-1),(u,1,1)],[(-1,u,1),(-1,u,-1),(1,u,-1)],[(-1,-1,u),(-1,1,u),(1,1,u)]]:
            rows.append(r'\draw[Guide!65,line width=.25pt] '+'--'.join(proj(*v) for v in data)+';')
        for b,t,d in [((-1,-1,u),u,'left'),((u,-1,-1),u if k==1 else -u,'below left'),((1,u,-1),u,'below right')]:
            if u==1 and d=='below left':d='below left,xshift=-3pt'
            if b==(-1,-1,-1) and d=='left':d='above left'
            rows.append(r'\node['+d+'] at '+proj(*b)+'{$'+str(t)+'$};')
    m=[i/10 for i in range(-10,11)]
    for a,b in pairwise(m):
        for d,c in pairwise(m[::-1]):
            z=h((a+b)/2,(c+d)/2)
            col='FieldTeal!'+str(round(9+52*z)) if z>=0 else 'ForceRed!'+str(round(10-82*z))
            rows.append(r'\draw[draw=BodyBlue!80,line width=.22pt,fill='+col+'] '+'--'.join([p(a,c),p(b,c),p(b,d),p(a,d)])+'--cycle;')
    a,b={1:(-.67,-.86),2:(.08,-.94),5:(.18,-.18)}[k]
    rows.append(r'\draw[load] (-1.78,2.63) node[left]{$\psi_'+str(k)+r'$} to[out=0,in=110] '+p(a,b)+';')
    return '\n'.join(rows+[r'\end{scope}'])
def skeleton(k):
    rows=[r'\begin{scope}[shift={'+pt(8,6.6 if k==1 else 0)+'}]']
    def p(x,y,z=0):
        if k==1:return pt(1.3*x+1.6*y,-.91*x+.47*y+1.42*z)
        return pt(1.65*x+1.23*y,-.22*x+1.09*y+.97*z)
    def path(opt,coords):rows.append(r'\draw['+opt+'] '+'--'.join(coords)+';')
    for x in [-1,0,1]:
        path('Guide,thin',[p(x,-1),p(x,1)])
        path('Guide,thin',[p(-1,x),p(1,x)])
    for x,y,r in [(1.53,0,r'\xi'),(0,1.53,r'\eta')]:
        path('axis',[p(.66*x,.66*y),p(x,y)+' node[right]{$'+r+'$}'])
    pos=['below','below left','below','above left','below','above','above','right'] if k==1 else ['below','below','below','left','below','above','above','right']
    for a,(x,y) in enumerate(nodes,1):
        rows.append(r'\node[dot,label='+pos[a-1]+':$'+str(a)+'$] at '+p(x,y)+'{};')
    for t in [-1,0,1]:
        m=[u/20 for u in range(-20,21)]
        path('profile' if t else 'FieldTeal,dashed',[p(x,t,shape(8,k,x,t)) for x in m])
        if k==1:path('profile' if t else 'FieldTeal,dashed',[p(t,y,shape(8,k,t,y)) for y in m])
    if k==2:
        for x in [-.5,0,.5]:
            path('FieldTeal',[p(x,-1,1-x*x),p(x,1)])
            path('thin,Guide',[p(x,-1),p(x,-1,1-x*x)])
        for x in [-.75,-.25,.25,.75]:path('guide',[p(x,-1,1-x*x),p(x,1)])
    path('guide',[p(k-2,-1),p(k-2,-1,1)+r' node[midway,left]{$1$}'])
    z=shape(8,k,0,0)
    path('ForceRed,thick',[p(0,0),p(0,0,z)])
    path('load',[pt(.99,-.48 if k==1 else -.14)+r' node[right,fill=white]{$\frac{1}{'+str(4 if k==1 else 2)+'}$}',p(0,0,z*.5)])
    return '\n'.join(rows+[r'\end{scope}'])
for n in [8,9]:
    pts=nodes.copy()
    if n==9:pts.insert(4,(0,0))
    for k in ([1,2,5] if n==9 else [1,2]):
        assert [shape(n,k,*v) for v in pts]==[int(i==k) for i in range(1,n+1)]
    rows=[r'\begin{tikzpicture}[font=\scriptsize,inner sep=1.1pt]',surface(n,1,0,6.6),surface(n,2,8 if n==9 else 0,6.6 if n==9 else 0)]
    if n==9:
        rows.append(r'\draw[profile,fill=Light] (-1.38,-1.38) rectangle (1.38,1.38);')
        for a,(x,y) in enumerate(pts,1):
            pos='above' if y==1 else 'below' if y==-1 else 'right' if x==1 else 'left'
            rows.append(r'\node[dot,label='+pos+':$'+str(a)+'$] at '+pt(x*1.38,y*1.38)+'{};')
        rows.append(surface(n,5,8,0))
    else:rows.extend([skeleton(1),skeleton(2)])
    rows.append(r'\end{tikzpicture}')
    Path('figures/fig-9.2.%d.tex'%(7 if n==9 else 9)).write_text('\n'.join(rows)+'\n')
