"""Example 10.6.2. Linear quadrilaterals in a wedge. NumPy and SciPy."""
from stokes import np,basis
from scipy.linalg import solve
mu=8.e-4
V=30
L=.36
a,b=8.e-4,4.e-4
def exact(x,y):
    h=a+(b-a)*x/L
    g=6*mu*V/h**2*(1-2*a*b/((a+b)*h))
    return (V-h*g*y/(2*mu))*(1-y/h),6*mu*V*L*(a-h)*(h-b)/h**2/(a*a-b*b),g*(y-h/2)-mu*V/h

def compute(n=16,m=8,gamma=1e8):
    x,z=np.meshgrid(np.linspace(0,L,n+1),np.linspace(0,1,m+1))
    y=z*(a+(b-a)*x/L)
    u=np.zeros((*x.shape,2)); u[0,:,0]=V
    ids=np.arange(u.size).reshape(u.shape)
    K=np.zeros((u.size,u.size))
    first=[]
    for j in range(m):
        for i in range(n):
            el=np.s_[j:j+2,i:i+2]
            pts=np.stack([x[el],y[el]],axis=2).reshape(-1,2)
            e=ids[el].ravel()
            for q in [2,1]:
                for r in np.polynomial.legendre.leggauss(q)[0]:
                    for s in np.polynomial.legendre.leggauss(q)[0]:
                        N,d=basis(r,1);M,c=basis(s,1)
                        D=np.array([np.kron(M,d),np.kron(c,N)])
                        J=D@pts
                        dx,dy=np.linalg.solve(J,D)
                        B=np.zeros((3,8))
                        B[0,::2]=dx; B[1,1::2]=dy
                        B[2,::2]=dy;B[2,1::2]=dx
                        div=B[0]+B[1]
                        if q==1 and j==0:first.append((pts.mean(axis=0),e,div,B[2]))
                        A=B.T@np.diag([2,2,1])@B if q==2 else 4*gamma*np.outer(div,div)
                        K[np.ix_(e,e)]+=np.linalg.det(J)*mu*A
    f=ids[1:-1].ravel()
    u=u.ravel()
    # The wedge is extremely slender. Diagonal scaling improves conditioning.
    k=K[np.ix_(f,f)]
    S=np.diag(k)**(-.5)
    u[f]=S*solve(S[:,None]*k*S,-S*(K@u)[f],assume_a='pos')
    return x,y,u.reshape(ids.shape)[:,:,0],np.array([(X,Y,-mu*gamma*(d@u[e]),-mu*b0@u[e]) for (X,Y),e,d,b0 in first])
if __name__=='__main__':
    for n in (16,18):
        x,y,u,q=compute(n)
        print(n,u[:,::n//2].round(3), (q*[10,1e4,.01,1]).round(4))
