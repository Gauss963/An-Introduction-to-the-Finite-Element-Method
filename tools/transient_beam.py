"""Clamped beam on the half-span. Equations (6.2.29), (6.2.53) and (6.2.56)."""
import numpy as np
from transient_heat import render

def system(n,kind='E',H=.01):
    h=.5/n
    p=2 if kind=='Q' else 1
    if kind=='E':
        ke=2*np.array([[6,-3*h,-6,-3*h],[-3*h,2*h*h,3*h,h*h],[-6,3*h,6,3*h],[-3*h,h*h,3*h,2*h*h]])/h**3
        me=h*np.array([[156,-22*h,54,13*h],[-22*h,4*h*h,-13*h,-3*h*h],[54,-13*h,156,22*h],[13*h,-3*h*h,22*h,4*h*h]])/420
        me+=H**2/12*np.array([[36,-3*h,-36,-3*h],[-3*h,4*h*h,3*h,-h*h],[-36,3*h,36,3*h],[-3*h,-h*h,3*h,4*h*h]])/(30*h)
    else:
        me=np.kron(h*np.array([[2,1],[1,2]])/6 if p==1 else h*np.array([[4,2,-1],[2,16,2],[-1,2,4]])/30,np.diag([1,H*H/12]))
        ke=np.zeros_like(me)
        for x in ([0.] if p==1 else [-1/np.sqrt(3),1/np.sqrt(3)]):
            N=[(1-x)/2,(1+x)/2] if p==1 else [x*(x-1)/2,1-x*x,x*(x+1)/2]
            D=np.array([-.5,.5] if p==1 else [x-.5,-2*x,x+.5])*2/h
            shear=np.column_stack([D,N]).ravel()
            bend=np.kron(D,[0,1])
            ke+=h/p*(4/H**2*np.outer(shear,shear)+np.outer(bend,bend))
    K=np.zeros((2*n*p+2,2*n*p+2))
    M=np.zeros_like(K)
    for i in range(n):
        j=slice(2*p*i,2*p*(i+1)+2)
        K[j,j]+=ke
        M[j,j]+=me
    x=np.linspace(0,.5,n*p+1)
    w=np.sin(np.pi*x)-np.pi*x*(1-x)
    theta=-np.pi*np.cos(np.pi*x)+np.pi*(1-2*x)
    return K[2:-1,2:-1],M[2:-1,2:-1],np.column_stack([w,theta]).ravel()[2:-1]

def solve(n,kind='E',g=.5,dt=.005,steps=100,H=.01):
    K,M,u=system(n,kind,H)
    beta=g/2
    v=np.zeros_like(u)
    a=np.linalg.solve(M,-K@u)
    values=[u[-1]]
    for j in range(steps):
        b=u+dt*v+(.5-beta)*dt**2*a
        u=np.linalg.solve(M+beta*dt**2*K,M@b)
        acc=(u-b)/(beta*dt*dt)
        v+=.5*dt*(a+acc)
        a=acc
        values.append(u[-1])
    return np.array(values)

def table():
    return np.column_stack([solve(n,k,g,steps=30)[::2] for n,k,g in [(1,'E',1/3),(2,'E',1/3),(1,'E',.5),(2,'E',.5),(4,'E',.5),(2,'L',.5),(4,'L',.5),(2,'Q',.5)]])

if __name__=='__main__':
    p=[]
    for dt,g,nt,c,mark,sty in [(.175,1/3,5,'ForceRed','square','thick,dashed'),(.15,1/3,10,'violet','diamond','thick'),(.05,1/3,29,'BodyBlue','*','semithick'),(.175,.5,9,'FieldTeal','o','dashed')]:
        p.append((np.arange(nt+1)*dt,solve(1,'E',g,dt,nt,0),c,mark,sty,r'$\Delta t=%g,\ \gamma=%s$'%(dt,'1/3' if g<.5 else '0.5'),1))
    render(5,p,2,-2,1.2,.5,.5,'%.1f','%.2f')
    t=np.arange(51)*.01
    p=[(t,solve(1)[::2],'ForceRed',None,'dashed,thick',r'1 element ($\Delta t=0.005$)',1),
       (t,solve(2)[::2],'BodyBlue','*','semithick',r'2 elements ($\Delta t=0.005$)',1)]
    render(6,p,.5,-.25,.25,.1,.05,'%.1f','%.2f')
    p=[]
    for n,k,c,m,sty,label in [(2,'L','ForceRed','diamond*','thick','TBT (2 linear elements)'),(4,'L','BodyBlue','*','semithick','TBT (4 linear elements)'),(2,'Q','FieldTeal','+','thick','TBT (2 quadratic elements)'),(2,'E','violet','o','dashed','EBT (2 elements)')]:
        p.append((t,solve(n,k)[::2],c,m,sty,label,1))
    render(7,p,.5,-.6,.4,.1,.10,'%.1f','%.2f')
    for line in table():print(' '.join('%.4f'%x for x in line))
