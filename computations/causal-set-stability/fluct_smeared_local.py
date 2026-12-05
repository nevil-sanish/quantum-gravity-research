"""Light local smeared-fluctuation proxy (research/15). Same estimator as kaggle/smeared-fluct
(eps-smeared GCB, 1403.1622 App. dampFluct): fixed diamond volume V (rho~ = 1), N sprinkled points,
eps = V/N, x = top tip, bump field sigma = 2 (here V = 100 so that N <= 4000 runs locally)."""
import json, sys, numpy as np, mpmath as mp
from math import comb
from fluct import sprinkle, OPS
from cut_count import admissible_affine
r8 = json.load(open("milp8_rational.json"))
b8 = [float(mp.mpf(x)) for x in r8["brat"]]; s = 1 / np.sqrt(6)
b8 = [b8[n] + [4, -36, 64, -32][n] * s for n in range(4)] + [float(eval(r8["free"][k])) for k in ("4", "5", "6", "7", "8")]
OPS["MILP8r"] = (float(admissible_affine(4, 8)[2]([mp.mpf(v) for v in b8])), np.array(b8))
def btilde(b, eps, nmax):
    n = np.arange(nmax + 1); r = eps / (1 - eps)
    poly = sum(b[m] * np.array([comb(int(k), m) for k in n], float) * r ** m for m in range(len(b)))
    return eps * np.exp(n * np.log1p(-eps)) * poly
V, sigma = 100.0, 2.0
T = (24 * V / np.pi) ** 0.25; tip = np.array([T / 2, 0, 0, 0]); c = tip - np.array([1.5 * sigma, 0, 0, 0])
phix = np.exp(-((tip - c) ** 2).sum() / sigma ** 2)
rng = np.random.default_rng(1)
for N in map(int, sys.argv[1:]):
    eps = V / N; out = {k: [] for k in OPS}
    for _ in range(60):
        P = sprinkle(N, T, rng)
        dt = P[None, :, 0] - P[:, None, 0]; dr = np.linalg.norm(P[None, :, 1:] - P[:, None, 1:], axis=2)
        k = (dt > dr).sum(1); phi = np.exp(-((P - c) ** 2).sum(1) / sigma ** 2)
        for name, (a, b) in OPS.items():
            bt = btilde(b, eps, k.max())
            out[name].append(a * phix + (bt[k] * phi).sum())
    s0 = np.std(out["minimal"])
    print(N, "eps=%.3f" % eps, {kk: (round(np.mean(v), 3), round(np.std(v), 3), round(np.std(v) / s0, 2)) for kk, v in out.items()}, flush=True)
