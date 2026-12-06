"""dS count with the IR pole cancelled (min-norm delta b) and a set so g(0) = -R l^2/2 = -6h^2. research/16 step 29."""
import sys, os, re, json, time, cmath, mpmath as mp
sys.path.insert(0,'.'); sys.path.insert(0,'../kaggle/ds-gcb-count')
from multiprocessing import Pool
from ds_gcb import basis
src=open('../kaggle/ds-gcb-count/ds_count.py').read()
OPS=eval(re.search(r'^OPS = (\{.*\})$',src,re.M).group(1)); AS=eval(re.search(r'^AS = (\{.*\})$',src,re.M).group(1))
mp.mp.dps=25
LMAX=max(len(b) for b in OPS.values())-1
def contour(h, Rb=60, nedge=int(os.environ.get("NE","200")), ncirc=32, nbig=64):
    zb=-mp.mpf(9)/4*h**2; d=zb/4
    xs=[-(Rb**(1-i/(nedge-1))*abs(d)**(i/(nedge-1)))+zb for i in range(nedge)]
    eps=mp.mpf("1e-25"); pts=[mp.mpc(x,eps) for x in xs]
    pts+=[zb+abs(d)*mp.expj(mp.pi*(1-2*j/ncirc)) for j in range(1,ncirc)]
    pts+=[mp.mpc(x,-eps) for x in reversed(xs)]
    pts+=[zb+Rb*mp.expj(-mp.pi+2*mp.pi*j/nbig) for j in range(1,nbig)]
    return pts
def work(a):
    Z,h=a; return basis(Z,h,LMAX)
if __name__=="__main__":
    out={}
    for h in [mp.mpf(s) for s in os.environ.get("HS","0.1,0.3").split(",")]:
        t0=time.time()
        Zr=mp.mpf("1e-7"); R=[Zr*x for x in basis(Zr,h,LMAX)]
        Zs=mp.mpf("1e-5"); Bs=basis(Zs,h,LMAX)
        pts=contour(h)
        with Pool(int(os.environ.get("NP","6"))) as p: Bv=p.map(work,[(Z,h) for Z in pts],chunksize=4)
        Bv=Bv+[Bv[0]]
        res={}
        for k in OPS:
            b=[mp.mpf(x) for x in OPS[k]]; n=len(b); Rk=R[:n]
            r0=mp.fsum(x*y for x,y in zip(b,Rk)); nrm=mp.fsum(x*x for x in Rk)
            b2=[b[i]-r0*Rk[i]/nrm for i in range(n)]
            # set a so that g(Zs) = -Zs - 6 h^2
            a2=(-Zs-6*h*h)-mp.fsum(x*y for x,y in zip(b2,Bs[:n]))
            g=[complex(a2+mp.fsum(x*y for x,y in zip(b2,B[:n]))) for B in Bv]
            ph=[cmath.phase(z) for z in g]; tot=0.0; mx=0.0
            for i in range(1,len(ph)):
                dp=(ph[i]-ph[i-1]+cmath.pi)%(2*cmath.pi)-cmath.pi; tot+=dp; mx=max(mx,abs(dp))
            res[k]={"res0":float(mp.re(r0)),"dbmax":float(max(abs(r0*x/nrm) for x in Rk)),"a2":float(mp.re(a2)),"winding":tot/(2*cmath.pi),"maxstep":mx}
        out[str(h)]=res; print("h",h,"t=%.0fs"%(time.time()-t0),json.dumps(res),flush=True)
        json.dump(out,open("ds_fixcount_%s.json"%os.environ.get("TAG","a"),"w"),indent=1)
