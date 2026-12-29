"""Rectangular membrane. Table 8.6.4, Newmark scheme, Figs. 8.6.5 and 8.6.6."""
from square_heat import assemble,pts,root,np,eigvalsh
def newmark(dt,gamma,T,tri=False):
    K,M,_=assemble(4,tri,2,1)
    K*=5
    x,y=np.meshgrid(np.arange(4)/2,np.arange(4)/4)
    u=.1*((4-x*x)*(1-y*y)).ravel()
    v=u*0
    a=np.linalg.solve(M,-K@u)
    t=np.arange(round(T/dt)+1)*dt
    history=[u[0]]
    for _ in t[1:]:
        p=u+dt*v+(1-gamma)*dt**2/2*a
        b=np.linalg.solve(M+gamma*dt**2/2*K,-K@p)
        u=p+gamma*dt**2/2*b
        v+=dt/2*(a+b)
        a=b
        history.append(u[0])
    return t,np.array(history)
def exact(t):
    m,n=np.meshgrid(*[np.arange(1.,82,2)]*2)
    w=np.pi/4*np.sqrt(5*(m*m+4*n*n))
    A=409.6/np.pi**6*np.sin(np.pi*m/2)*np.sin(np.pi*n/2)/(m*n)**3
    return np.array([(A*np.cos(w*s)).sum() for s in t])
if __name__=='__main__':
    for tri in (True,False):
        for n in (2,4,8):
            K,M,_=assemble(n,tri,4,2,True)
            print(tri,n,np.sqrt(eigvalsh(5*K,M)[:9]).round(4))
        K,M,_=assemble(4,tri,2,1)
        L=eigvalsh(5*K,M)[-1]
        print('max',L,'dt',np.sqrt(12/L),newmark(.125,1/3,3.25,tri)[1].round(3))
def graph(number):
    unstable=number==5
    xt,yt=(3.5,8) if unstable else (2.5,.5)
    X,Y=8.9/xt,4.45/yt
    s=[fr'\begin{{tikzpicture}}[font=\small,x={X:.6f}cm,y={Y:.6f}cm]',fr'\draw[profile] (0,-{yt}) rectangle ({xt},{yt});']
    for x in np.arange(0,xt+.001,.1):
        main=round(x*10)%5==0
        d=(.18 if main else .09)/Y
        label=fr' node[below]{{{x:.1f}}}' if main else ''
        s.append(fr'\draw[Guide] ({x:.1f},{yt})--++(0,{d:.5f}) ({x:.1f},-{yt})--++(0,-{d:.5f}){label};')
    for j in range(-20 if unstable else -10,21 if unstable else 11):
        y=j*(.4 if unstable else .05)
        d=(.18 if j%5==0 else .09)/X
        label=' node[left]{$'+(f'{y:.0f}' if unstable else f'{y:.2f}')+'$}' if j%5==0 else ''
        s.append(fr'\draw[Guide] ({xt},{y:.4f})--++({d:.5f},0) (0,{y:.4f})--++(-{d:.5f},0){label};')
    s.extend([fr'\node[below=6mm] at ({xt/2},-{yt}){{Time, $t$}};',r'\node[xshift=-17mm,rotate=90] at (0,0){Deflection, $u(2,1,t)$};'])
    if unstable:
        # Preserve the printed key. The diamond series is digitized; its x spacing
        # and the legend's time step disagree. It is not a new simulation.
        s.append(r'''\node[anchor=north west,align=left] at (.09,7.65) {$4\times4$ mesh of linear triangular elements\\in a quadrant of the original domain\\$\Delta t_{\rm cri}=0.1058$};
\draw[Guide,rounded corners] (.27,-6.8) rectangle (2.9,-2.72);''')
        for j,(style,tr,label) in enumerate([
            ('BodyBlue,mark=*',newmark(.125,.5,3.5),'0.125,\\ \\alpha=0.5,\\ \\gamma=0.5'),
            ('FieldTeal,mark=triangle*,dotted',newmark(.1,1/3,3.5),'0.125,\\ \\alpha=0.5,\\ \\gamma=1/3'),
            ('ForceRed,mark=diamond*,dashed',(np.arange(27)*.125,[.4,.36,.24,.08,-.15,-.33,-.42,-.4,-.33,-.15,.06,.26,.36,.46,.28,.28,-.12,.04,-.65,.08,-1.13,.83,-1.77,2.49,-3.36,5.72,-7.6]),'0.1,\\ \\alpha=0.5,\\ \\gamma=1/3')]):
            x,y=tr
            s.append(fr'\draw[{style},mark size=1.55pt,semithick] plot coordinates {{'+pts(x[1:],y[1:])+'};')
            s.append(fr'\draw[{style},mark size=1.7pt] plot coordinates {{(.45,{-3.5-1.25*j})}} node[right=2mm]{{$\Delta t={label}$}};')
    else:
        x=np.linspace(0,2.5,301)
        s.append(r'\draw[BodyBlue,thick] plot coordinates {'+pts(x,exact(x))+'};')
        s.append(r'\draw[ForceRed,densely dotted,mark options={solid},mark=o,mark size=1.3pt] plot coordinates {'+pts(*newmark(.025,.5,2.5))+'};')
        s.append(r'''\draw[BodyBlue,thick] (.46,.37)--(.78,.37) node[right]{Exact};
\draw[ForceRed,dotted,mark options={solid},mark=o] plot coordinates {(.46,.28)(.62,.28)(.78,.28)} node[right]{FEM};
\node[align=center] at (1.55,-.36){$\Delta t=0.025$\\$\alpha=0.5,\ \gamma=0.5$};''')
    s.append(r'\end{tikzpicture}')
    (root/f'figures/fig-8.6.{number}.tex').write_text('\n'.join(s)+'\n')
if __name__=='__main__': graph(5);graph(6)
