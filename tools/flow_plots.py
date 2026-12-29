"""Regenerate the Chapter 10 line plots from the two local Stokes solvers."""
from pathlib import Path
from stokes import np,plates,lid,solve
from slider import compute,exact
from scipy.interpolate import PchipInterpolator
out=Path(__file__).resolve().parents[1]/'figures'
def fig():
    global s
    s=[r'\begin{tikzpicture}[font=\footnotesize,line cap=round]']
def save(i):
    (out/f'fig-10.6.{i}.tex').write_text('\n'.join(s+['\\end{tikzpicture}\n']))
def axes(x0,x1,y0,y1,dx,dy,xlab,ylab,w=9,h=8,shift=0,fx='g',fy='g',box=False):
    global xy
    def xy(x,y):
        return '(%g,%g)'%(shift+w*(x-x0)/(x1-x0),h*(y-y0)/(y1-y0))
    s.append(r'\draw[Ink] '+xy(x0,y1)+'--'+xy(x0,y0)+'--'+xy(x1,y0)+('--'+xy(x1,y1)+'--cycle' if box else '')+';')
    for a,b,t,fmt,horiz in [(x0,x1,dx,fx,True),(y0,y1,dy,fy,False)]:
        for j,v in enumerate(np.linspace(a,b,5*round((b-a)/t)+1)):
            p,q=(xy(v,y0),xy(v,y1)) if horiz else (xy(x0,v),xy(x1,v))
            length=.07 if j%5 else .14
            tick='(0,-%g)'%length if horiz else '(-%g,0)'%length
            txt='' if j%5 else r' node[%s]{$%s$}'%('below' if horiz else 'left',format(v if abs(v)>1e-10 else 0,fmt))
            s.append(r'\draw[Guide,thin] '+p+'--+'+tick+txt+';')
            if box:s.append(r'\draw[Guide,thin] '+q+'--+'+tick.replace('-','')+';')
    s.append(r'\node[below=17pt] at '+xy((x0+x1)/2,y0)+'{'+xlab+'};')
    s.append(r'\node[rotate=90,align=center] at '+xy(x0-1.37*(x1-x0)/w,(y0+y1)/2)+'{'+ylab+'};')
def plot(x,y,style='BodyBlue,thick'):
    s.append(r'\draw['+style+'] plot coordinates {'+' '.join(xy(a,b) for a,b in zip(x,y))+'};')
def marker(m,col,r=1.7):
    return 'only marks,mark=%s,mark size=%gpt,%s,mark options={fill=%s}'%(m,r,col,col if '*' in m else 'white')
def key(x,y,txt,m='',col='BodyBlue'):
    s.append(r'\begin{scope}[shift={'+xy(x,y)+'}]')
    if m:s.append(r'\draw['+marker(m,col)+'] plot coordinates {(0,0)};')
    else:s.append(r'\draw['+col+',thick] (-.24,0)--(.24,0);')
    s.append(r'\node[right] at (.31,0){'+txt+r'};\end{scope}')
def label(x,y,t,pos='',dest=None):
    s.append(r'\node[align=left,'+pos+'] (lab) at '+xy(x,y)+'{'+t+'};')
    if dest:s.append(r'\draw[thin,Guide] (lab)--'+xy(*dest)+';')
def smooth(x,y,style='BodyBlue,thick'):
    t=np.linspace(x[0],x[-1],101)
    plot(PchipInterpolator(x,y)(t),t,style)
fig()
axes(0,4.5,0,2,.5,.5,r'Horizontal velocity, $v_x$',r'Distance, $y$',10,6.8,fy='.1f')
y=np.linspace(0,2,90)
for v in [3,4.5]:plot(v*(1-y*y/4),y)
for fine in [True,False]:
    X,Y,u,p=plates(2,fine=fine)
    for a,m,col in [(4,'o' if fine else '*','FieldTeal'),(6,'diamond' if fine else 'diamond*','ForceRed')]:
        plot(u[:,list(X).index(a)],Y,marker(m,col,2.1))
label(1.5,.81,'$v_x$ at $x=4$','FieldTeal')
label(3.52,1.53,'$v_x$ at $x=6$','ForceRed')
key(.49,.21,'Analytical solution')
save(2)
fig()
for top in (True,False):
    axes(0,6,0 if top else -1,10 if top else 8,1,1,r'Distance, $x$',r'Pressure, $P$',5.23,7.6,0 if top else 7.75)
    x=np.linspace(0,6,81);plot(x,3/16*(36+(4 if top else 0)-x*x))
    for fine in ([True,False] if top else [True]):
        p=plates(2,fine=fine)[-1]
        p=p[p[:,1]==(max if top else min)(p[:,1])]
        plot(p[:,0],p[:,2],'FieldTeal,semithick' if fine else 'ForceRed,semithick')
        plot(p[:,0],p[:,2],marker('o' if fine and top else '*','FieldTeal' if fine else 'ForceRed'))
    if top:
        label(3.64,8.65,r'FEM solution\\$(y=0.1875)$',dest=(2.8,6.62))
        label(1.8,3.9,r'Analytical\\solution $(y=2)$','BodyBlue',dest=(3.6,5.07))
    else:
        label(2.08,3.14,r'FEM solution\\$(y=0.0625)$',dest=(3.79,4.64))
        label(2.21,1.1,r'Analytical\\solution $(y=0)$','BodyBlue',dest=(4.61,2.765))
save(3)
X,Y,u,q=compute()
fig()
axes(0,30,0,8,5,1,r'Velocity, $v_x(x_0,y)$',r'Height, $h(x)$ $(\times10^{-4})$',9,7.9)
for i,(m,c) in enumerate([('diamond','FieldTeal'),('diamond*','ForceRed'),('*','Ink')]):
    y=np.linspace(0,Y[-1,i*8],101)
    plot(exact(.18*i,y)[0],y*1e4)
    plot(u[:,i*8],Y[:,i*8]*1e4,marker(m,c,2))
    key(1.45,1.58-.56*i,'FEM, $x_0=%g$'%(.18*i),m,c)
key(1.45,2.17,'Analytical')
save(5)
fig()
axes(0,.36,0,150,.04,25,r'Distance, $x$',r'Pressure, $P\times 10^{-2}$\\Shear stress, $\sigma_{xy}$',10.3,8.4,fx='.2f',box=True)
x=np.linspace(0,.36,150);_,p,t=exact(x,0)
plot(x,p/100);plot(x,-t)
plot(q[:,0],q[:,2]/100,marker('*','ForceRed'))
plot(q[:,0],q[:,3],marker('diamond*','FieldTeal',2))
key(.079,26,'Analytical')
key(.079,17,r'Pressure $\times\,10^{-2}$','*','ForceRed')
key(.079,8,'Shear stress','diamond*','FieldTeal')
save(6)
for pressure in (False,True):
    fig()
    if pressure:axes(0,1,-15,15,.1,5,'Horizontal distance, $x$','Pressure, $P$',9.5,9,fx='.1f',box=True)
    else:axes(-.2,1,0,1,.1,.1,'Horizontal velocity, $v_x(0.5,y)$','Distance, $y$',9.5,9,fx='.1f',fy='.1f',box=True)
    for j,(k,e,m,col) in enumerate([(1,2,'diamond','ForceRed'),(2,2,'o','FieldTeal'),(1,8,'diamond*','BodyBlue'),(2,8,'*','Ink')]):
        u,p=lid(k,10**e)
        y=np.arange(9)/8
        if pressure:
            x=p[:,0]
            if j==2:
                r=np.linspace(min(x),max(x),101)
                plot(r,PchipInterpolator(x,p[:,2])(r),'Guide')
            plot(x,p[:,2],marker(m,col,2 if e==8 else 2.5))
        else:
            if j==3:smooth(y,u,'Guide')
            plot(u,y,marker(m,col,2 if e==8 else 2.45))
        key(.095 if pressure else .16,12.3-2.02*j if pressure else .54-.065*j,
            ('$8\\times8$L4' if k==1 else '$4\\times4$Q9')+r' mesh ($\gamma=10^%d$)'%e,m,col)
    save(9 if pressure else 8)
X=np.arange(17)/16
Y=np.r_[np.arange(12)/16,np.arange(24,33)/32]
steady=solve(X,Y,cavity=True)[0][0,:,8,0]
fig()
axes(-.4,1,0,1,.2,.1,'Horizontal velocity, $v_x(0.5,y)$','Distance, $y$',9.4,8.65,fx='.1f',fy='.1f',box=True)
for y,u,m,c in [(np.arange(9)/8,lid()[0],'diamond*','BodyBlue'),(Y,steady,'*','ForceRed')]:
    smooth(y,u,c)
    plot(u,y,marker(m,c,2))
label(.37,.55,'Penalty FEM')
key(.18,.45,r'$8\times8$ mesh','diamond*','BodyBlue')
key(.18,.38,r'$16\times20$ mesh','*','ForceRed')
save(10)
fig()
axes(0,4.5,0,2.5,.5,.5,'Velocity, $v_x(6,y)$','Coordinate, $y$',11.3,6.4,fx='.1f',fy='.2f')
h,_=solve(np.arange(7),np.arange(5)*.5,2,dt=.1,steps=14)
for j,(i,m,c) in enumerate([(1,'diamond','BodyBlue'),(2,'diamond*','FieldTeal'),(5,'*','ForceRed'),(10,'o','Ink'),(14,'','Guide')]):
    y=np.arange(9)/4
    u=h[i-1,:,-1,0]
    if m:
        plot(u,y,c+',dashed')
        plot(u,y,marker(m,c,2))
    else:plot(u,y,c+',thick')
    key(.41,1.52-.25*j,'$t=%.1f$'%(i/10)+('' if m else ' (steady state)'),m,c)
label(.89,.24,r'$\Delta t=0.1$')
save(11)
fig()
axes(-.2,1,0,1,.1,.1,'Horizontal velocity, $v_x(0.5,y,t)$','Distance, $y$',10,9.6,fx='.1f',fy='.1f',box=True)
h,_=solve(X,Y,cavity=True,dt=.001,steps=100)
label(.52,.674,r"Stokes’ flow\\$16\times20$Q4 mesh\\$\Delta t=0.001$",'align=center')
for j,(i,m,c) in enumerate([(10,'o','FieldTeal'),(20,'diamond','BodyBlue'),(30,'triangle','ForceRed'),(50,'triangle*','FieldTeal'),(100,'diamond*','BodyBlue'),(0,'*','Ink')]):
    u=h[i-1,:,8,0] if i else steady
    plot(u,Y,c)
    plot(u,Y,marker(m,c,1.35 if i==0 else 1.95))
    key(.33,.516-.062*j,'$t=%.2f$'%(i/1000) if i else 'Steady state',m,c)
save(12)
