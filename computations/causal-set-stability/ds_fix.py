import sys, re, mpmath as mp
sys.path.insert(0,'.'); sys.path.insert(0,'../kaggle/ds-gcb-count')
from ds_gcb import basis
from gcb import admissible_affine
src=open('../kaggle/ds-gcb-count/ds_count.py').read()
OPS=eval(re.search(r'^OPS = (\{.*\})$',src,re.M).group(1)); AS=eval(re.search(r'^AS = (\{.*\})$',src,re.M).group(1))
mp.mp.dps=25
name=sys.argv[1]; h=mp.mpf(sys.argv[2]); L=len(OPS[name])-1
b=[mp.mpf(x) for x in OPS[name]]; a=mp.mpf(AS[name])
_,null,aof=admissible_affine(4,L)
Zs=mp.mpf("1e-7")
R=[Zs*x for x in basis(Zs,h,L)]
res=mp.fsum(x*y for x,y in zip(b,R)); print("residue",mp.nstr(res,8),"null dim",len(null))
# min-norm shift in null space killing the residue
rv=[mp.fsum(R[i]*v[i] for i in range(L+1)) for v in null]
nrm=mp.fsum(x*x for x in rv); t=[-res*x/nrm for x in rv]
b2=[b[i]+mp.fsum(t[j]*null[j][i] for j in range(len(null))) for i in range(L+1)]
print("shift max",mp.nstr(max(abs(x-y) for x,y in zip(b,b2)),5))
a2=aof(b2) if callable(aof) else a
print("a",mp.nstr(a,8),"a2",mp.nstr(a2,8))
R2=mp.fsum(x*y for x,y in zip(b2,R)); print("new residue",mp.nstr(R2,5))
zs=[mp.mpf(x) for x in ("1e-4","1e-3","0.01","0.03","0.1","0.15","0.2","0.3","0.5","1","2","4")]+[-x*h*h for x in (0.1,0.5,1,2)]
for Z in sorted(zs):
    B=basis(Z,h,L); g=a2+mp.fsum(x*y for x,y in zip(b2,B))
    print(mp.nstr(Z,4), mp.nstr(g.real,8), flush=True)
