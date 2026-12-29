"""Reassemble the meshes in Figs. 8.4.2–3. Report differences from print."""
from itertools import product
from pathlib import Path
import numpy as np

def fem(n, mesh=0):
    grid = np.array([0, .125, .25, .375, .5, .75, 1]) if n==6 else np.linspace(0,1,n+1)
    xy = np.array(list(product(grid,repeat=2)))
    index = {tuple(p):i for i,p in enumerate(xy)}
    A = np.zeros((len(xy),len(xy)))
    b = np.zeros(len(xy))
    for i,j in product(range(n), repeat=2):
        p = i*(n+1)+j
        q = [p,p+n+1,p+n+2,p+1]
        a,h = xy[q[2]]-xy[p]
        if mesh:
            if mesh==3 or (mesh==2 and i!=j):
                q = q[1:]+q[:1]
            for tri in (q[:3], q[2:]+q[:1]):
                grad = np.linalg.inv(np.column_stack((np.ones(3),xy[tri])))[1:]
                A[np.ix_(tri,tri)] += a*h/2*grad.T@grad
                b[tri] += a*h/6
        else:
            k = (h/a*np.array([[2,-2,-1,1],[-2,2,1,-1],[-1,1,2,-2],[1,-1,-2,2]])
                 +a/h*np.array([[2,1,-1,-2],[1,2,-2,-1],[-1,-2,2,1],[-2,-1,1,2]]))/6
            A[np.ix_(q,q)] += k
            b[q] += a*h/4
    interior = np.all(xy<1,axis=1)
    u = np.zeros_like(b)
    u[interior] = np.linalg.solve(A[np.ix_(interior,interior)],b[interior])
    return {key:u[val] for key,val in index.items()}

def series(x,y):
    n = np.arange(1,101)
    a = (n-.5)*np.pi
    return .5*(1-y*y)+2*np.sum((-1.)**n*np.cos(a*y)*np.cosh(a*x)/np.cosh(a)/a**3)

def check(k, solutions):
    text = (Path(__file__).resolve().parents[1]/'chapter8.tex').read_text()
    rows = text.split(r'\tabcap{8.4.'+str(k)+'}')[1].split(r'\midrule')[1].split(r'\bottomrule')[0].strip().splitlines()
    for row in rows:
        vals = row.rstrip(' \\').split(' & ')
        pos = [(0,0),(.5,0),(0,.5),(.5,.5)][int(vals.pop(0))-1] if k==1 else (float(vals.pop(0)),float(vals.pop(0)))
        nums = [s.get(pos) for s in solutions]+[series(*pos)]
        for j,(orig,v) in enumerate(zip(vals,nums,strict=True)):
            if orig != ('---' if v is None else f'{v:.5f}'):
                print('8.4.'+str(k),pos,('series' if j==len(solutions) else f'mesh {j+1}'), orig,'vs',v)

if __name__=='__main__':
    check(1,[fem(2,i) for i in (1,2,3)])
    check(2,[fem(n) for n in (2,4,6,8)])
