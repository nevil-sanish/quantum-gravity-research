import sys, json, re, mpmath as mp
sys.path.insert(0,'.'); sys.path.insert(0,'../kaggle/ds-gcb-count')
from ds_gcb import basis
src=open('../kaggle/ds-gcb-count/ds_count.py').read()
OPS=eval(re.search(r'^OPS = (\{.*\})$',src,re.M).group(1)); AS=eval(re.search(r'^AS = (\{.*\})$',src,re.M).group(1))
mp.mp.dps=25
name=sys.argv[1]; h=mp.mpf(sys.argv[2])
b=[mp.mpf(x) for x in OPS[name]]; a=mp.mpf(AS[name])
zs=[mp.mpf(x) for x in ("1e-4","3e-4","1e-3","3e-3","0.01","0.03","0.1","0.2","0.3","0.5","1","2","4")]
zs+= [-x*h*h for x in (0.1,0.5,1,2)]
for Z in sorted(zs):
    B=basis(Z,h,len(b)-1)
    g=a+mp.fsum(x*y for x,y in zip(b,B))
    print(mp.nstr(Z,4), mp.nstr(g.real,8), mp.nstr(g.imag,3), flush=True)
