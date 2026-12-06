import sys, time, mpmath as mp
sys.path.insert(0,'.')
import ds_gcb
from ds_gcb import basis
mp.mp.dps = 25
h = mp.mpf(sys.argv[1]) if len(sys.argv)>1 else mp.mpf("0.1")
L = 5
t0=time.time()
for Z in (mp.mpf("1e-5"), mp.mpf("1e-6")):
    B = basis(Z, h, L)
    print("Z",Z,"Z*B_n:",[mp.nstr(Z*x,10) for x in B], "t=%.0fs"%(time.time()-t0), flush=True)
