import random
import numpy as np
def theory(l,m):
 rho=l/m;ws=1/(m-l);wq=ws-1/m;return np.array([wq,ws,l*wq,rho,l*ws,1-rho])
def sim(l,m,N,seed):
 rng=random.Random(seed);arr=0.;dep=0.;a=[];b=[];e=[]
 for i in range(N):
  arr+=rng.expovariate(l);start=max(arr,dep);dep=start+rng.expovariate(m);a.append(arr);b.append(start);e.append(dep)
 cutoff=dep;arr+=rng.expovariate(l)
 extra=0
 while arr<cutoff:
  extra+=cutoff-arr;arr+=rng.expovariate(l)
 a,b,e=map(np.array,(a,b,e));ws=np.mean(e-a);wq=ws-1/m;lq=(np.sum(b-a)+extra)/cutoff;u=np.sum(e-b)/cutoff
 return np.array([wq,ws,lq,u, lq+u,1-u])

lam, mu, seed = 0.2, 0.5, 2027
print("Theory:", theory(lam,mu))
print("Simulation:",sim(lam,mu,10000,seed))
for l in [lam*.5,lam*.75,lam,lam*1.1]:
    print(l,sim(l,mu,10000,seed))
for n in [100,1000,10000]:
    print(n,[sim(lam,mu,n,k)[0] for k in [seed,seed+1,seed+2]])
