"""Step 28 (research/16): de Sitter-invariant mean GCB spectrum.
dS4, Hubble H, non-locality scale l, h = H l; all lengths in units of l (rho~ = 1).
(1) Exact causal-interval volume. Conformally flat chart ds^2 = (d eta^2 ... )/(H eta)^2; put both points on
    r = 0 at eta1 = -e^u, eta2 = -1 (u = H tau, tau = proper time). The diamond is the flat one,
    |r| < min(eta - eta1, eta2 - eta), so V_H(u) = (4pi/3) int r^3 / eta^4 d eta (closed form below),
    V(tau) = V_H(h tau) / h^4  ->  pi tau^4 / 24 as h -> 0.
(2) By dS invariance the mean GCB maps a Casimir eigenfunction to a multiple of itself. Its eigenvalue is
    g_dS(Z) = a + sum_n b_n B_n(Z),  B_n = int_0^inf dt [sinh^3(h t)/h^3] V^n/n! e^{-V} f(t),
    where f is the decaying solution of the hyperboloid radial equation f'' + 3 h coth(h t) f' = Z f,
    f = N sinh(u)^-1 Q^1_{nu-1/2}(cosh u), nu = sqrt(9/4 + Z/h^2), normalized so f ~ 4 pi/(Z t^2), t -> 0.
    Flat limit: f -> 4 pi K1(sqrt Z t)/(sqrt Z t), B_n -> the 1403.1622 basis (gcb.basis_values, D = 4).
    Z = k^2 l^2 with dS Casimir eigenvalue -Box = -k^2 ... i.e. m^2 = -k^2 for the mode; the branch point
    moves from Z = 0 to Z = -9h^2/4 (principal series edge)."""
import mpmath as mp
mp.mp.dps = 40
PI = mp.pi

def VH(u):
    e1, e2 = -mp.e ** u, mp.mpf(-1); em = (e1 + e2) / 2
    F = lambda x, c: mp.log(-x) + 3 * c / x - 3 * c ** 2 / (2 * x ** 2) + c ** 3 / (3 * x ** 3)
    return 4 * PI / 3 * ((F(em, e1) - F(e1, e1)) - (F(e2, e2) - F(em, e2)))

def V(t, h):
    if h == 0: return PI * t ** 4 / 24
    u = h * t
    if u < mp.mpf("1e-3"):  # series to avoid cancellation: pi t^4/24 (1 + c2 u^2 ...), fitted below
        return PI * t ** 4 / 24 * (1 + _c2 * u ** 2 + _c4 * u ** 4)
    return VH(u) / h ** 4

def _fit():
    us = [mp.mpf("0.05"), mp.mpf("0.1")]
    r = [(VH(u) / (PI * u ** 4 / 24) - 1) for u in us]
    c4 = (r[1] / us[1] ** 2 - r[0] / us[0] ** 2) / (us[1] ** 2 - us[0] ** 2); c2 = r[0] / us[0] ** 2 - c4 * us[0] ** 2
    return c2, c4
_c2, _c4 = _fit()

def fker(t, Z, h):
    if h == 0 or h * t < mp.mpf("1e-6"):  # flat form: relative error O(u^2) there
        w = mp.sqrt(Z); return 4 * PI * mp.besselk(1, w * t) / (w * t)
    u = h * t; nu = mp.sqrt(mp.mpf(9) / 4 + Z / h ** 2)
    return (-4 * PI * h ** 2 / Z) * mp.legenq(nu - mp.mpf(1) / 2, 1, mp.cosh(u), type=3) / mp.sinh(u)

_NC = {}
def _norm(Z, h):
    key = (complex(Z), float(h))
    if key not in _NC:
        u = mp.mpf("1e-12"); t = u / h; nu = mp.sqrt(mp.mpf(9) / 4 + Z / h ** 2)
        raw = mp.legenq(nu - mp.mpf(1) / 2, 1, mp.cosh(u), type=3) / mp.sinh(u)
        _NC[key] = (4 * PI / (Z * t ** 2)) / raw
    return _NC[key]

NODES = None
def basis(Z, h, L, tmax=6):
    """[B_0..B_L](Z) by tanh-sinh on [0, tmax] (e^{-V} kills the rest), one f evaluation per node."""
    Z = mp.mpc(Z)
    def integrand_vec(t):
        if t == 0: return [mp.mpf(0)] * (L + 1)
        w = (mp.sinh(h * t) / h) ** 3 if h and h * t > mp.mpf('1e-6') else t ** 3
        v = V(t, h); f = fker(t, Z, h); e = mp.exp(-v) * w * f
        out, p = [], mp.mpf(1)
        for n in range(L + 1):
            out.append(e * p); p = p * v / (n + 1)
        return out
    res = [mp.mpf(0)] * (L + 1)
    for n in range(L + 1):
        pass
    # vector quadrature: reuse nodes via mp.quad on each component with a cache
    cache = {}
    def comp(n):
        def g(t):
            k = mp.nstr(t, 30)
            if k not in cache: cache[k] = integrand_vec(t)
            return cache[k][n]
        return mp.quad(g, [0, 1, 2, 3, tmax])
    return [comp(n) for n in range(L + 1)]

def gds(Z, h, a, b):
    B = basis(Z, h, len(b) - 1)
    return a + mp.fsum(bn * Bn for bn, Bn in zip(b, B))

# ---------------- Kaggle driver (research/16 step 28): zero count of g_dS in C minus (-inf, -9h^2/4]
import json, sys, time, os, cmath
from multiprocessing import Pool
OPS = {"minimal": [1.632993161855452, -14.696938456699069, 26.127890589687233, -13.063945294843617], "L5cand": [1.586118161855452, -18.65006345669907, 60.37789058968723, -99.31394529484362, 86.0, -30.0], "MILP6": [1.2978454857515431, -12.958548298113275, 32.44362676745305, -32.443626767457744, -2.970360687024936, 32.443626767452585, -17.812563268061197], "MILP7": [1.0868722177625385, -9.371988759755602, 17.534746575193598, -5.52299521147982, -17.534746575161623, 10.082203419912389, 17.534746575193346, -13.808838241664859], "MILP8": [0.9879509871470877, -7.530332688330969, 10.274704612178816, 2.567234767468552, -10.274704612178814, -5.4976741802560465, 10.274704612178814, 9.472821113971403, -10.274704612178814], "MILP9": [0.882112236904574, -6.141076624569219, 6.665955137885696, 4.42647969760424, -6.665955137885708, -6.665955137885719, 4.658226811736672, 6.665955137885708, 2.840213016209463, -6.665955137885708], "MILP10": [0.7577319173638064, -4.8470346641682305, 4.311826975969375, 4.649064211082678, -4.847034664167236, -4.847034664166515, 0.13974840502855645, 4.8470346641665, 4.847034664167236, -0.1643021811090095, -4.847034664167153], "MILP11": [0.6614017364514863, -3.8748487779100493, 2.6861755111099797, 3.8748487779099605, -1.6700909405559365, -3.874848777910047, -3.8748487779101275, 3.819270956514563, 3.874848777910047, 3.874848777910047, -1.6219084856098678, -3.874848777910047], "MILP12": [0.6002698395255432, -3.1659789331355377, 1.3625220433221372, 3.165978933135559, 0.6783266488504089, -3.165978933135544, -3.165978933135544, -0.5333118919507246, 3.165978933135544, 3.165978933135544, 3.165978933135544, -2.1078066397473862, -3.165978933135544], "MILP13": [0.5431147987235412, -2.542222769391312, 0.29523052381588144, 2.5422227693913193, 2.3137215457904703, -2.542222769391315, -2.542222769391315, -2.542222769391315, 1.906318416545832, 2.542222769391315, 2.542222769391315, 2.542222769391315, -2.5161625154844125, -2.542222769391315], "MILP14": [0.4985822251490606, -2.148317956063149, -0.14711744738479382, 2.148317956063149, 2.1483179560631425, -1.2358511296825374, -2.1483179560631425, -2.1483179560631425, -0.457183939723309, 2.1483179560631425, 2.1483179560631425, 2.1483179560631425, 1.3415702916415952, -2.1483179560631425, -2.1483179560631425]}
AS = {"minimal": -1.6329931618554514, "L5cand": -1.523618161855438, "MILP6": -1.432477381075815, "MILP7": -1.3521996968974468, "MILP8": -1.3175485517653935, "MILP9": -1.2693228209160978, "MILP10": -1.2017670047831797, "MILP11": -1.1455319775086787, "MILP12": -1.1130335542293937, "MILP13": -1.080834834118978, "MILP14": -1.0516563738526845}
LMAX = max(len(b) for b in OPS.values()) - 1

mp.mp.dps=25
def contour(h, Rb=60, nedge=int(os.environ.get("NE","240")), ncirc=32, nbig=64):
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
    for h in [mp.mpf(s) for s in os.environ.get("HS","0.1,0.2").split(",")]:
        t0=time.time()
        Zr=mp.mpf("1e-7"); R=[Zr*x for x in basis(Zr,h,LMAX)]
        Zs=mp.mpf("1e-5"); Bs=basis(Zs,h,LMAX)
        pts=contour(h)
        with Pool(int(os.environ.get("NP","4"))) as p: Bv=p.map(work,[(Z,h) for Z in pts],chunksize=4)
        Bv=Bv+[Bv[0]]
        res={}
        for k in OPS:
            b=[mp.mpf(x) for x in OPS[k]]; n=len(b); Rk=R[:n]
            r0=mp.fsum(x*y for x,y in zip(b,Rk)); nrm=mp.fsum(x*x for x in Rk)
            res[k]={}
            for var in ("minnorm","top","first","noareset"):
                if var in ("minnorm","noareset"): b2=[b[i]-r0*Rk[i]/nrm for i in range(n)]
                elif var=="top": b2=list(b); b2[-1]=b[-1]-r0/Rk[-1]
                else: b2=list(b); b2[0]=b[0]-r0/Rk[0]
                if var=="noareset": a2=mp.mpf(AS[k])
                else: a2=(-Zs-6*h*h)-mp.fsum(x*y for x,y in zip(b2,Bs[:n]))
                g=[complex(a2+mp.fsum(x*y for x,y in zip(b2,B[:n]))) for B in Bv]
                ph=[cmath.phase(z) for z in g]; tot=0.0; mx=0.0
                for i in range(1,len(ph)):
                    dp=(ph[i]-ph[i-1]+cmath.pi)%(2*cmath.pi)-cmath.pi; tot+=dp; mx=max(mx,abs(dp))
                g0=complex(a2+mp.fsum(x*y for x,y in zip(b2,Bs[:n])))
                res[k][var]={"dbmax":float(max(abs(x-y) for x,y in zip(b,b2))),"g0":g0.real,"winding":tot/(2*cmath.pi),"maxstep":mx}
        out[str(h)]=res; print("h",h,"t=%.0fs"%(time.time()-t0),json.dumps(res),flush=True)
        json.dump(out,open("ds_fixrobust.json","w"),indent=1)
