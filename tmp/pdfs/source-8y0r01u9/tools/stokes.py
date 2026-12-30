"""Selective integration for the plane Stokes examples of Chapter 10.
Run with NumPy and SciPy. Velocity DOFs alternate u,v by node, x varying fastest.
"""
import numpy as np
from functools import lru_cache
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

def basis(x,k):
    if k==1:return [(1-x)/2,(1+x)/2],[-.5,.5]
    return [x*(x-1)/2,1-x*x,x*(x+1)/2],[x-.5,-2*x,x+.5]

@lru_cache(None)
def local(w,h,k,mu):
    n=2*(k+1)**2
    K=np.zeros((n,n)); M=K.copy(); G=K.copy()
    divs=[]
    for m in [k+1,k]:
        vals,wt=np.polynomial.legendre.leggauss(m)
        for y,b in zip(vals,wt):
            for x,a in zip(vals,wt):
                Nx,Dx=basis(x,k); Ny,Dy=basis(y,k)
                W=a*b*w*h/4
                dx=np.kron(Ny,Dx)*2/w; dy=np.kron(Dy,Nx)*2/h
                if m==k:
                    div=np.column_stack([dx,dy]).ravel()
                    G+=W*np.outer(div,div)
                    divs.append((x,y,div))
                else:
                    N=np.kron(Ny,Nx)
                    M+=W*np.kron(np.outer(N,N),np.eye(2))
                    B=np.zeros((3,n))
                    B[0,::2]=dx; B[1,1::2]=dy
                    B[2,::2]=dy; B[2,1::2]=dx
                    K+=W*mu*B.T@np.diag([2,2,1])@B
    return K,M,G,divs

def solve(X,Y,k=1,gamma=1e8,cavity=False,dt=0,steps=1,theta=.5,mu=1.):
    nx,ny=len(X)-1,len(Y)-1
    shape=(ny*k+1,nx*k+1,2)
    u=np.zeros(shape); fix=np.zeros(shape,bool)
    if cavity:
        fix[[0,-1]]=True;fix[:,[0,-1]]=True;u[-1,:,0]=1.
    else:
        fix[-1]=True;fix[:,0,0]=True;fix[0,:,1]=True;u[-1,:,1]=-1.
    free=np.flatnonzero(~fix.ravel()); u=u.ravel()
    ids=np.arange(len(u)).reshape(shape)
    I=[];J=[];A=[];B=[];post=[]
    for j,h in enumerate(np.diff(Y)):
        for i,w in enumerate(np.diff(X)):
            K,M,G,D=local(w,h,k,mu)
            e=ids[j*k:j*k+k+1,i*k:i*k+k+1].ravel()
            I.extend(np.repeat(e,e.size)); J.extend(np.tile(e,e.size))
            A.extend((K+gamma*G).ravel());B.extend(M.ravel())
            for x,y,d in D:post.append((X[i]+w*(1+x)/2,Y[j]+h*(1+y)/2,d,e))
    K,M=[coo_matrix((t,(I,J))).tocsc() for t in (A,B)]
    A=K if not dt else M/dt+theta*K
    lu=splu(A[free,:][:,free])
    r=-A@u
    if dt:prev=M/dt-(1-theta)*K
    old=np.zeros_like(u)
    history=[]
    for j in range(steps):
        rhs=r+prev@old if dt else r
        u[free]=lu.solve(rhs[free])
        old=u.copy()
        history.append(old.reshape(shape))
    return np.array(history),np.array([(x,y,-gamma*d@u[e]) for x,y,d,e in post])
def lid(k=1,gamma=1e8):
    t=np.linspace(0,1,8//k+1)
    h,p=solve(t,t,k,gamma,True)
    return h[-1,:,4,0],p[p[:,1]==p[:,1].max()]
def plates(k=1,gamma=1e8,fine=False):
    X=np.array([0,1,2,3,4,4.5,5,5.25,5.5,5.75,6])
    Y=np.array([0,.25,.5,1,1.5,1.75,2])
    if fine:
        X=np.interp(np.linspace(0,10,21),np.arange(11),X)
        Y=np.linspace(0,2,17)
    h,p=solve(X[::k],Y[::k],k,gamma)
    return X,Y,h[-1,:,:,0],p
if __name__=='__main__':
    for g in (1.,100,1e8):
        for k in (1,2):
            print(k,g,plates(k,g)[2][0].round(4))
    for g in (100,1e8):
        for k in (1,2):
            u,p=lid(k,g);print(k,g,u.round(4),p[:,2].round(4))
    for k in (1,2):
        X,Y,u,p=plates(k,fine=True)
        print(k,u[:,-1].round(3),p[p[:,1]==p[:,1].max(),2].round(3),p[p[:,1]==p[:,1].min(),2].round(3))
