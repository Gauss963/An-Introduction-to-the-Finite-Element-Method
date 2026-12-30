"""Check the 45 temperatures in Fig. 14.3.3 with trilinear bricks."""
import numpy as np
from itertools import product

def matrices(n,h):
    k=np.zeros((n+1,n+1))
    m=k.copy()
    for j in range(n):
        k[j:j+2,j:j+2]+=np.array([[1,-1],[-1,1]])/h
        m[j:j+2,j:j+2]+=np.array([[2,1],[1,2]])*(h/6)
    return k,m

def solve():
    kx,mx=matrices(4,.25)
    ky,my=matrices(2,.25)
    kz,mz=matrices(2,2.5)
    K=(np.kron(kz,np.kron(my,mx))+np.kron(mz,np.kron(ky,mx))
       +np.kron(mz,np.kron(my,kx)))
    free=[z*15+y*5+x for z,y,x in product(range(3),(1,2),(1,2,3))]
    u=np.zeros(45)
    u[::5]=100
    u[free]=np.linalg.solve(K[np.ix_(free,free)],-(K@u)[free])
    return u.reshape(3,3,5)

if __name__=='__main__':
    u=solve()
    print(u.round(4))
    assert np.allclose(u,u[0])
