import numpy as np
W0,RI,DW,RO=4000,4800,7000,7200;PER=W0+RI+DW+RO
def rp(u,a,b): return np.clip((u-a)/(b-a),0,1)
def RN(r,d0,d1):
    N=400;a=lambda u:np.minimum(rp(u,0,r),1-rp(u,d0,d1));P=[0.];v=0
    for i in range(1,N+1):
        dv=a((i-.5)/N)/N;P.append(P[-1]+(v+dv/2)/N);v+=dv
    P=np.array(P)
    def f(u):
        g=np.asarray(u)*N;i=np.minimum(g.astype(int),N-1);return (P[i]+(P[i+1]-P[i])*(g-i))/P[N]
    f.a=lambda u:a(u)/P[N]
    return f
RA=RN(.2,.71,.81);RD=RN(.1,.4,.85)
def x_cur(m,fr,to):
    s=m-W0
    return np.where(m<W0,fr,np.where(s<RI,fr*(1-np.sin(s/RI*np.pi/2)),np.where(s<RI+DW,0,to*(1-np.cos((s-RI-DW)/RO*np.pi/2)))))
def x_new(m,fr,to):
    s=m-W0
    return np.where(m<W0,fr,np.where(s<RI,fr*RA(np.clip(1-s/RI,0,1)),np.where(s<RI+DW,0,to*RD(np.clip((s-RI-DW)/RO,0,1)))))

def acc_new(m,fr,to):
    s=m-W0
    return np.where(m<W0,0,np.where(s<RI,fr*RA.a(np.clip(1-s/RI,0,1))/RI**2,np.where(s<RI+DW,0,to*RD.a(np.clip((s-RI-DW)/RO,0,1))/RO**2)))
