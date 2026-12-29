"""Channel flow. Reproduce Table 8.5.2 and the plots of Example 8.5.5."""
import numpy as np
from itertools import product
from pathlib import Path

out=Path(__file__).resolve().parents[1]/'figures'
def mesh(n,ratio):
    theta=np.linspace(0,np.pi/2,n+1)
    outer=np.column_stack((np.maximum(0,np.linspace(-4,4,n+1)),np.minimum(2,np.linspace(0,4,n+1))))
    wall=np.column_stack((4-np.cos(theta),np.sin(theta)))
    weight=np.r_[0,np.cumsum(np.linspace(ratio,1,n))][:,None]
    return np.vstack([a+(b-a)*weight/weight[-1] for a,b in zip(outer,wall)])
def solve(tri=False):
    xy=mesh(4,6)
    cells=[]
    for j,i in product(range(4), repeat=2):
        p=5*j+i
        if tri:
            if j<2:
                cells.extend(([p,p+1,p+6],[p,p+6,p+5]))
            else:
                cells.extend(([p,p+1,p+5],[p+1,p+6,p+5]))
        else: cells.append([p,p+1,p+6,p+5])
    A=np.zeros((25,25))
    grad=[]
    for t in cells:
        if tri:
            M=np.column_stack((np.ones(3),xy[t]))
            G=np.linalg.inv(M)[1:]
            grad.append(G)
            A[np.ix_(t,t)]+=np.linalg.det(M)/2*G.T@G
        else:
            def shape(r,s):
                return np.array([[s-1,1-s,1+s,-1-s],[r-1,-1-r,1+r,1-r]])/4
            for r,s in product([-1/np.sqrt(3),1/np.sqrt(3)],repeat=2):
                H=shape(r,s)
                J=H@xy[t]
                G=np.linalg.solve(J,H)
                A[np.ix_(t,t)]+=np.linalg.det(J)*G.T@G
            grad.append(np.linalg.solve(shape(0,0)@xy[t],shape(0,0)))
    stream=np.zeros(25)
    boundary=[0,1,2,3,4,9,14,19,24,5,10,15,20]
    stream[[5,10,15,20]]=[1,2,2,2]
    free=np.setdiff1d(np.arange(25),boundary)
    stream[free]=np.linalg.solve(A[np.ix_(free,free)],(-A@stream)[free])
    pot=np.zeros(25)
    pot[:20]=np.linalg.solve(A[:20,:20],np.r_[.5,0,0,0,0,1,0,0,0,0,.5,np.zeros(9)])
    for i in [6,7,8,11,12,13,16,17,18,21,22,23]:
        print(i+1, *np.round(xy[i],4), round(stream[i],4))
    field=[]
    for k,(t,G) in enumerate(zip(cells,grad),1):
        x,y=xy[t].mean(axis=0)
        a=np.arctan2(y,4-x)
        sv=(G@stream[t])[::-1]*[1,-1]
        pv=-G@pot[t]
        field.append([x,y,*pv])
        if k in ([1,3,5,7,15,24,32] if tri else [1,2,3,4,8,12,16]):
            print(k, 'vx', round(sv[0],5),round(pv[0],5),'angle, vt',np.round([np.degrees(a),*(np.array([sv,pv])@[np.sin(a),np.cos(a)])],5))
    print(pot.reshape(5,5).round(3))
    return xy,cells,stream,pot,np.array(field)
if __name__=='__main__':
    solve(True)
    xy,cells,psi,phi,field=solve()

def detailed():
    # 42 nodes, indexed as drawn in Fig. 8.5.10. Spacing read from the scan.
    th=np.arange(7)*np.pi/12
    far=np.column_stack((np.maximum(0,np.linspace(-4,4,7)),np.minimum(2,np.arange(7)*2/3)))
    wall=np.column_stack((4-np.cos(th),np.sin(th)))
    f=np.array([0,.32,.567,.752,.89,1])[:,None]
    return np.vstack([a+f*(b-a) for a,b in zip(far,wall)])

def pt(p):
    return '(%.5f,%.5f)'%tuple(p)
def plot_mesh():
    coords=detailed()*2.74
    parts=[]
    s=parts.append
    s(r'\begin{tikzpicture}[font=\small]')
    for part in 'ab':
        s(r'\begin{scope}[yshift='+('0' if part=='a' else '-9.75')+'cm]')
        s(r'\draw[guide] (10.96,0) circle(2.74);')
        s(r'\draw[Guide] (0,0)--(14,0) (10.96,0)--(10.96,-2.94);')
        for i in range(7):
            s(r'\draw[mesh] '+pt(coords[i*6])+'--'+pt(coords[i*6+5])+';')
        for i in range(6):
            s(r'\draw[mesh] '+'--'.join(map(pt,coords[i::6]))+';')
        for j,i in product(range(6),range(5)):
            n=j*6+i
            q=np.array([n,n+1,n+7,n+6])
            e=5*j+i+1
            if part=='a':
                a,b=(0,2) if j<3 else (1,3)
                s(r'\draw[guide] '+pt(coords[q[a]])+'--'+pt(coords[q[b]])+';')
                for k,t in enumerate(([0,1,2],[0,2,3]) if j<3 else ([0,1,3],[1,2,3])):
                    label=2*e+k-1
                    if label in (1,2,3,4,11,12,21,22,31,32,41,42,51,52):
                        c=coords[q[t]].mean(axis=0)
                        if label in (1,3):c[1]+=.04
                        s(r'\node[member,inner sep=1pt,fill=white] at '+pt(c)+f'{{{label}}};')
            elif e in (1,2,3,6,11,16,21,26):
                s(r'\node[member,fill=white] at '+pt(coords[q].mean(axis=0))+f'{{{e}}};')
        for i,p in enumerate(coords,1):
            pos='below left' if i==6 else 'below' if i<=6 else 'left' if i in (7,13,19) else 'above' if i in (25,31,37,14,20,26,32) else 'above left' if i==8 else 'right' if i in (38,39,40) else ''
            s(r'\node[joint,inner sep=1pt] at '+pt(p)+'{};')
            if pos:s(fr'\node[{pos},font=\scriptsize,inner sep=2.3pt,fill=white,fill opacity=.76,text opacity=1,outer sep=2pt] at '+pt(p)+f'{{{i}}};')
        for n,x,y in [(12,8.76,.55),(18,9.46,.98),(24,10.04,1.38),(30,10.6,1.89),(36,11.37,2.33),(41,11.57,3.055),(42,12.17,2.7)]:
            s(r'\draw[Guide,thin] '+pt(coords[n-1])+'--'+pt([x,y])+fr' node[fill=white,inner sep=.75pt,text=Ink,font=\scriptsize]{{{n}}};')
        idx=60 if part=='a' else 30
        s(r'\draw[FieldTeal] (10.86,3.21)--(12.34,4.15) node[member,fill=white]{'+str(idx)+'};')
        s(r'\node at (5.48,-1.45){('+part+r')};\end{scope}')
    s(r'\end{tikzpicture}')
    (out/'fig-8.5.10.tex').write_text('\n'.join(parts)+'\n')

def plot_profiles():
    # Fig. 8.5.12 has six sectors and five layers. Trace the published broken
    # contours rather than ascribing the separate 25-node data to these plots.
    arr=[]
    s=arr.append
    s(r'\begin{tikzpicture}[font=\scriptsize]')
    for j,name in enumerate('abc'):
        s(fr'\begin{{scope}}[yshift={-7.55*j}cm,x=3.03cm,y=3.03cm]')
        s(r'''\draw[profile] (0,0) rectangle (4,2);
\foreach \x in {0,.5,1,1.5,2,2.5,3,3.5,4}\draw (\x,.043)--(\x,0) node[below]{\pgfmathprintnumber{\x}};
\foreach \y in {0,.5,1,1.5,2}\draw (.043,\y)--(0,\y) node[left]{\pgfmathprintnumber{\y}};
\node at (2,-.305){('''+name+r')};')
        if j==0:
            # x at inflow, two intermediate rays, near-wall rays and exit.
            curves=[[(0,.04),(1.97,.047),(2.31,.126),(2.9,.282),(3.23,.89),(3.59,1.02),(4,1.04)],
                [(0,.125),(1.47,.137),(2.11,.159),(2.64,.31),(3.18,.92),(3.58,1.063),(4,1.098)],
                [(0,.25),(1.49,.28),(2.13,.33),(2.73,.512),(3.24,.986),(3.60,1.115),(4,1.152)],
                [(0,.375),(1.41,.402),(2.14,.415),(2.76,.643),(3.27,1.058),(3.61,1.164),(4,1.21)],
                [(0,.5),(1.39,.521),(2.17,.60),(2.83,.786),(3.33,1.118),(3.64,1.219),(4,1.275)],
                [(0,.625),(1.36,.644),(2.20,.73),(2.86,.92),(3.39,1.174),(3.68,1.273),(4,1.335)],
                [(0,.75),(1.35,.77),(2.22,.85),(2.9,1.04),(3.44,1.24),(3.7,1.334),(4,1.395)],
                [(0,.875),(1.35,.89),(2.24,.98),(2.92,1.194),(3.48,1.33),(3.72,1.387),(4,1.457)],
                [(0,1),(1.36,1.02),(2.25,1.11),(2.94,1.28),(3.48,1.4),(3.77,1.466),(4,1.516)]]
            for k in range(9,16):
                v=k/8
                curves.append([(x,2-(2-y)*(2-v)**1.05) for x,y in curves[8]])
            for k,c in enumerate(curves):
                s(r'\draw[FieldTeal,thin] '+'--'.join(map(pt,c))+';')
            for k,y in [(3,'0.4'),(7,'0.9'),(11,'1.4'),(14,'1.8')]:
                for a,b,x in [(0,1,1.25-.033*k),(2,3,2.56-.042*(k-3)),(4,5,3.665-.016*(k-3))]:
                    p,q=np.array(curves[k][a]),np.array(curves[k][b])
                    x=min(q[0]-.04,max(p[0]+.05,x))
                    m=(q[1]-p[1])/(q[0]-p[0])
                    s(fr'\node[font=\tiny,rotate={np.degrees(np.arctan(m)):.1f},text=FieldTeal,fill=white,inner sep=.38pt] at '+pt((x,p[1]+(x-p[0])*m))+'{'+y+'};')
        elif j==1:
            # Positions read at top, then along the lower or curved boundary.
            top=[.30,.60,.9,1.20,1.51,1.79,2.04,2.32,2.58,2.82,3.03,3.22,3.42,3.61,3.81]
            bot=[.30,.60,.91,1.22,1.56,1.90,2.31,2.85,3.04,3.16,3.35,3.48,3.61,3.76,3.87]
            for i,(a,b) in enumerate(zip(top,bot)):
                y=0 if b<=3 else np.sqrt(1-(4-b)**2)
                ps=[(a+(b-a)*t**1.42,2-(2-y)*t) for t in (0,.25,.5,.67,.86,1)]
                s(r'\draw[FieldTeal,thin] '+'--'.join(map(pt,ps))+';')
                if i%2==0 and i<14:
                    val=['4.6','4.0','3.4','2.8','2.2','1.5','0.9'][i//2]
                    s(r'\path '+pt(ps[2])+'--'+pt(ps[3])+r' node[pos=.32,sloped,allow upside down,fill=white,inner sep=.4pt,text=FieldTeal]{'+val+'};')
        else:
            # Read from the mesh drawn in part (c). Column rows start at inlet.
            px=np.array([[[0,0],[.30,0],[.74,0],[1.33,0],[2.10,0],[3,0]],
             [[0,.62],[.3,.59],[.74,.55],[1.34,.49],[2.12,.37],[3.034,.259]],
             [[0,1.26],[.30,1.16],[.77,1.08],[1.41,.96],[2.19,.78],[3.134,.5]],
             [[0,2],[.31,1.87],[.80,1.68],[1.47,1.40],[2.29,1.08],[3.293,.707]],
             [[1.33,2],[1.51,1.88],[1.84,1.73],[2.26,1.51],[2.82,1.18],[3.50,.866]],
             [[2.66,2],[2.73,1.91],[2.87,1.79],[3.12,1.55],[3.39,1.29],[3.741,.966]],
             [[4,2],[4,1.92],[4,1.77],[4,1.54],[4,1.29],[4,1]]])
            for line in [*px[1:-1],*px.transpose(1,0,2)[1:-1]]:
                s(r'\draw[Guide!65,dashed,thin] '+'--'.join(map(pt,line))+';')
            for row in range(6):
                for col in range(5):
                    center=px[row:row+2,col:col+2].mean(axis=(0,1))
                    vx=[1,1,1,1.02,1.05,1.12][row]+[0,0,.02,.2,.52][col]*row/4
                    angle=[0,2,5,10,22,9][row]*col/4
                    if col==4:
                        angle=[12,24,29,23,11,7][row]
                        vx=[.59,.81,1.13,1.43,1.62,1.85][row]
                    sen=np.deg2rad(angle)
                    dp=np.array([np.cos(sen),np.sin(sen)])*.084*vx
                    s(r'\draw[ForceRed,semithick,-{Stealth[length=1.35mm]}] '+pt(center-dp)+'--'+pt(center+dp)+';')
        s(r'\draw[profile,fill=Light] (3,0) arc[start angle=180,end angle=90,radius=1]--(4,0)--cycle;\end{scope}')
    s(r'\end{tikzpicture}')
    (out/'fig-8.5.12.tex').write_text('\n'.join(arr)+'\n')
if __name__=='__main__':
    plot_mesh()
    plot_profiles()
