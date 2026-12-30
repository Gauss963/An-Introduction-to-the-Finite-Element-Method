"""Examples 14.4.1 and 14.4.2. Selective quadrature, Newton and Picard iterations."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from stokes import basis,local

def cavity(nx,ny,k,reynolds,beta=1.,tol=.01,limit=80,graded=False):
    w,h=1/nx,1/ny

    shape=(ny*k+1,nx*k+1,2)
    v=np.zeros(shape); v[-1,:,0]=1
    ids=np.arange(v.size).reshape(shape)
    f=ids[1:-1,1:-1].ravel()
    e=np.array([ids[j*k:j*k+k+1,i*k:i*k+k+1].ravel()
        for j in range(ny) for i in range(nx)])
    ij=np.repeat(e,e.shape[1],axis=1).ravel(),np.tile(e,(1,e.shape[1])).ravel()
    n=(k+1)**2
    def coeff(h):
        K,_,G,_=local(w,h,k,1.)
        C=np.zeros((n,2,n,n))
        t,q=np.polynomial.legendre.leggauss(k+1)
        for x,a in zip(t,q):
            for y,b in zip(t,q):
                X,dX=basis(x,k);Y,dY=basis(y,k)
                N=np.kron(Y,X)
                D=np.array([np.kron(Y,dX)*2/w,np.kron(dY,X)*2/h])
                C+=w*h*a*b/4*np.einsum('l,i,dj->ldij',N,N,D)
        return K+1.e8*G,C.reshape(2*n,n*n)
    if graded:
        assert (nx,ny,k)==(16,20,1)
        parts=[(slice(0,12*nx),*coeff(1/16)),(slice(12*nx,None),*coeff(1/32))]
    else:parts=[(slice(None),*coeff(h))]
    v=v.ravel()
    last=np.zeros_like(v)
    approx=last.copy()
    for Re in reynolds:
        for it in range(1,limit+1):
            ke=np.empty((nx*ny,n*2,n*2))
            for region,linear,C in parts:
                kc=(approx[e[region]]@C).reshape(-1,n,n)
                ke[region]=linear+Re*np.kron(kc,np.eye(2))
            A=coo_matrix((ke.ravel(),ij),shape=(len(v),)*2).tocsc()
            u=v.copy()
            u[f]=spsolve(A[f,:][:,f],(-A@v)[f])
            err=np.linalg.norm(u-last)/np.linalg.norm(u)
            approx=beta*u+(1-beta)*last
            last=u
            if err<tol:break
        yield Re,it,u.reshape(shape)[:,nx*k//2,0]

def beam(n,newton):
    h=50/n
    u=np.zeros(3*(n+1))
    free=np.r_[3:len(u)-3,len(u)-2]
    ids=np.arange(6)[None,:]+3*np.arange(n)[:,None]
    a=np.array([-1,0,0,1,0,0])/h
    b=np.array([0,-1.5/h,.25,0,1.5/h,.25])
    base=30e6*h*np.outer(a,a)
    for x in .5+np.array([-1,1])/np.sqrt(12):
        d=np.array([0,12*x-6,(4-6*x)*h,0,6-12*x,(2-6*x)*h])/h**2
        base+=30e6*h/24*np.outer(d,d)
    for q in range(1,11):
        for it in range(1,26):
            A=np.zeros((len(u),)*2)
            r=np.zeros_like(u)
            for e in ids:
                g=u[e]@b
                L=base+30e6*h*(g*np.outer(b,a)+.5*g*np.outer(a,b)+.5*g*g*np.outer(b,b))
                r[e]+=q*h/2*np.array([0,1,-h/6,0,1,h/6])-L@u[e]
                if newton:L+=30e6*h*(.5*g*np.outer(a,b)+(u[e]@a+g*g)*np.outer(b,b))
                A[np.ix_(e,e)]+=L
            du=np.linalg.solve(A[np.ix_(free,free)],r[free])
            u[free]+=du
            if np.linalg.norm(du)<.001*np.linalg.norm(u):break
        yield round(float(u[-2]),4),it

if __name__=='__main__':
    for k in (1,2):
        for r,t,z in cavity(8//k,8//k,k,[100,500,700]):
            print(k,r,t,z.round(4))
    for newton in (False,True):
        for n in (4,8):print(list(beam(n,newton)))
    for r,t,z in cavity(16,20,1,range(500,10001,500),.5,graded=True):
        print(r,t,z.round(4))
