"""Targeted search for the sufficient stability condition (research/12, Stieltjes form):
a < 0 and Re g~ < 0 at every zero of Im g~ on the upper cut edge.  Minimise
    f(t) = max Re g~(x+i0) over zeros of Im g~(x+i0), x < 0
over the free parameters t (L - 3 of them) with Nelder-Mead from random restarts.
f < 0 (with status ok) would give N = 0.  Penalties: a >= 0 -> 1e3 + a; unresolved count -> 1e3.

Usage: python -u optimize56.py L NRESTARTS [seed]
"""
import json
import sys
import time
from multiprocessing import Pool

import numpy as np

import cut_count as cc
import scan56 as s56


def f(t):
    G = s56._G
    t = np.asarray(t, dtype=float)
    b = G["bs"] + t @ G["null"]
    a = G["a_bs"] + t @ G["a_null"]
    if a >= 0:
        return 1e3 + a, None
    xs = G["xs"]
    r = cc.theta_count(xs, xs + G["R"] @ b, a, b[0])
    if r["status"] == "check":
        r = cc.refine_count(xs, G["R"], b, a)
    if r["status"] != "ok":
        return 1e3, r
    m = r["max_re_at_imzero"]
    return (a if m is None else m), r


def nelder_mead(x0, scale, maxit=400, tol=1e-6):
    n = len(x0)
    S = [np.array(x0, float)] + [np.array(x0, float) + scale * e for e in np.eye(n)]
    F = [f(x)[0] for x in S]
    for _ in range(maxit):
        o = np.argsort(F); S = [S[i] for i in o]; F = [F[i] for i in o]
        if abs(F[-1] - F[0]) < tol and np.max(np.abs(np.array(S) - S[0])) < tol * (1 + np.abs(S[0]).max()):
            break
        c = np.mean(S[:-1], axis=0)
        xr = c + (c - S[-1]); fr = f(xr)[0]
        if fr < F[0]:
            xe = c + 2 * (c - S[-1]); fe = f(xe)[0]
            S[-1], F[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < F[-2]:
            S[-1], F[-1] = xr, fr
        else:
            xc = c + 0.5 * (S[-1] - c); fc = f(xc)[0]
            if fc < F[-1]:
                S[-1], F[-1] = xc, fc
            else:
                S = [S[0]] + [S[0] + 0.5 * (x - S[0]) for x in S[1:]]
                F = [F[0]] + [f(x)[0] for x in S[1:]]
    i = int(np.argmin(F))
    return S[i], F[i]


def job(args):
    seed, k = args
    rng = np.random.default_rng(seed)
    if seed % 2:
        x0 = rng.uniform(-500, 500, k)
    else:
        x0 = rng.choice([-1, 1], k) * 10 ** rng.uniform(-1, 3.3, k)
    scale = max(1.0, 0.2 * np.abs(x0).max())
    x, fx = nelder_mead(x0, scale)
    x, fx = nelder_mead(x, max(0.5, 0.02 * np.abs(x).max()))  # restart from the optimum
    _, r = f(x)
    N = r.get("N") if r else None
    return [list(map(float, x)), float(fx), N, float(s56._G["a_bs"] + x @ s56._G["a_null"])]


if __name__ == "__main__":
    L, NR = int(sys.argv[1]), int(sys.argv[2])
    seed0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    t0 = time.time()
    res = []
    with Pool(12, initializer=s56._init, initargs=(L,)) as pool:
        for i, r in enumerate(pool.imap_unordered(job, [(seed0 + j, L - 3) for j in range(NR)])):
            res.append(r)
            if i % 10 == 0:
                b = min(res, key=lambda q: q[1])
                print(f"  {i+1}/{NR} best f={b[1]:.5g} N={b[2]} t={b[0]} a={b[3]:.4g}  {time.time()-t0:.0f}s", flush=True)
    res.sort(key=lambda q: q[1])
    json.dump(res, open(f"{cc.HERE}/opt_L{L}_n{NR}_s{seed0}.json", "w"))
    print(f"L={L}: {NR} restarts, {time.time()-t0:.0f}s. Top 10 (t, f=max Re at Im-zeros, N, a):")
    for r in res[:10]:
        print("  ", r)
    Ns = [r[2] for r in res if r[2] is not None]
    print("  N over optima:", {n: Ns.count(n) for n in sorted(set(Ns))})
