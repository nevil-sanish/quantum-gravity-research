"""Step 16: fluctuations of the eps-smeared GCB (1403.1622 App. dampFluct) as rho grows at fixed rho~.
Fixed 4D causal diamond of volume V (units rho~ = 1), sprinkle N points (rho = N/V, eps = 1/rho), x = top tip.
B~Phi = a*phi(x) + sum_y bt[n(y)] phi(y), bt_n = eps(1-eps)^n sum_m C(n,m) b_m (eps/(1-eps))^m.
Mean -> continuum GCB at rho~; we record mean and std over sprinklings for minimal (L=3) and L=5 candidate."""
import numpy as np, torch, json, time
from math import comb
dev = "cuda" if torch.cuda.is_available() else "cpu"
s6 = 1/np.sqrt(6)
OPS = {"minimal": (-4*s6, np.array([4, -36, 64, -32])*s6),
       "L5cand": (7/64-4*s6, np.array([-3/64+4*s6, -253/64-36*s6, 137/4+64*s6, -345/4-32*s6, 86, -30]))}
def btilde(b, eps, nmax):
    n = np.arange(nmax+1, dtype=float); r = eps/(1-eps)
    poly = sum(b[m]*np.array([comb(int(k), m) for k in n], float)*r**m for m in range(len(b)))
    return eps*np.exp(n*np.log1p(-eps))*poly
def sprinkle(N, T, rng):
    n = rng.poisson(N); pts = []; got = 0
    while got < n:
        t = rng.uniform(-T/2, T/2, 4*n); x = rng.uniform(-T/2, T/2, (4*n, 3))
        ok = np.abs(t) + np.linalg.norm(x, axis=1) < T/2
        pts.append(np.c_[t[ok], x[ok]]); got += ok.sum()
    return np.vstack(pts)[:n]
def counts(P):
    Pt = torch.tensor(P, device=dev, dtype=torch.float64); k = torch.empty(len(P), device=dev, dtype=torch.int64)
    for i in range(0, len(P), 1024):
        A = Pt[i:i+1024]; dt = Pt[None, :, 0] - A[:, None, 0]
        dr = torch.cdist(A[:, 1:], Pt[:, 1:]); k[i:i+1024] = (dt > dr).sum(1)
    return k.cpu().numpy()
V, sigma = 1000.0, 2.0
T = (24*V/np.pi)**0.25; tip = np.array([T/2, 0, 0, 0]); c = tip - np.array([1.5*sigma, 0, 0, 0])
phix = np.exp(-((tip-c)**2).sum()/sigma**2)
res = []; rng = np.random.default_rng(1)
for N, reps in [(2000, 200), (4000, 200), (8000, 150), (16000, 100), (32000, 60), (50000, 40)]:
    eps = V/N; t0 = time.time(); bt = {k: btilde(b, eps, int(1.2*N)+100) for k, (a, b) in OPS.items()}
    out = {k: [] for k in OPS}
    for _ in range(reps):
        P = sprinkle(N, T, rng); k = counts(P); phi = np.exp(-((P-c)**2).sum(1)/sigma**2)
        for name, (a, b) in OPS.items():
            out[name].append(a*phix + (bt[name][k]*phi).sum())
    row = {"N": N, "eps": eps, "reps": reps, **{f"{n}_mean": float(np.mean(v)) for n, v in out.items()},
           **{f"{n}_std": float(np.std(v)) for n, v in out.items()}}
    res.append(row); print(json.dumps(row), f"{time.time()-t0:.0f}s", flush=True)
json.dump(res, open("results.json", "w"), indent=1)
