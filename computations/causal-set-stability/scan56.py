"""Parallel cut-count scans for L = 5, 6 (a < 0 only), using cut_count.theta_count / refine_count.

Usage:
  python -u scan56.py grid L T step [center...]   # cube [c-T, c+T]^(L-3) with given step
  python -u scan56.py pts L file.json             # explicit list of t vectors
Output: scan_<tag>.json = {"L", "cols", "rows"} with rows [t..., a, N, status, Theta/pi, max_re_at_imzero, rho0sign, Xreq]
"""
import itertools
import json
import sys
import time
from multiprocessing import Pool

import mpmath as mp
import numpy as np

import cut_count as cc
from gcb import admissible_affine

HERE = cc.HERE
_G = {}


def _init(L):
    xs, R = cc.load_basis()
    bs, null, af = admissible_affine(4, L)
    bsf = np.array([float(v) for v in bs])
    nf = np.array([[float(v) for v in u] for u in null]).reshape(len(null), L + 1)
    a_bs = float(af(bs))
    a_null = np.array([float(af(u)) for u in null])
    lc = [cc.low_coeffs(n) for n in range(L + 1)]
    beta2 = np.array([float(c[5]) for c in lc])
    _G.update(xs=xs, R=R[:, :L + 1], bs=bsf, null=nf, a_bs=a_bs, a_null=a_null, beta2=beta2, L=L)


def eval_t(t):
    t = np.asarray(t, dtype=float)
    b = _G["bs"] + t @ _G["null"]
    a = _G["a_bs"] + t @ _G["a_null"]
    if a >= 0:
        return None
    xs = _G["xs"]
    r = cc.theta_count(xs, xs + _G["R"] @ b, a, b[0])
    if r["status"] == "check":
        r = cc.refine_count(xs, _G["R"], b, a)
    return [*map(float, t), float(a), r.get("N"), r["status"], r.get("Theta_over_pi"),
            r.get("max_re_at_imzero"), int(np.sign(b @ _G["beta2"])), r.get("Xreq")]


def run(L, pts, tag, nproc=12):
    t0 = time.time()
    rows = []
    with Pool(nproc, initializer=_init, initargs=(L,)) as pool:
        for i, r in enumerate(pool.imap(eval_t, pts, chunksize=256)):
            if r is not None:
                rows.append(r)
            if i % 20000 == 0:
                print(f"  {i}/{len(pts)} kept={len(rows)} t={time.time()-t0:.0f}s", flush=True)
    cols = [f"t{k}" for k in range(L - 3)] + ["a", "N", "status", "Theta_over_pi", "max_re_at_imzero", "rho0sign", "Xreq"]
    json.dump({"L": L, "cols": cols, "rows": rows}, open(f"{HERE}/scan_{tag}.json", "w"))
    summarize(L, rows, tag, time.time() - t0)
    return rows


def summarize(L, rows, tag, dt=0.0):
    k = L - 3
    ok = [r for r in rows if r[k + 2] == "ok"]
    other = {}
    for r in rows:
        if r[k + 2] != "ok":
            other[r[k + 2]] = other.get(r[k + 2], 0) + 1
    Ns = [r[k + 1] for r in ok]
    print(f"[{tag}] {len(rows)} a<0 pts, ok={len(ok)}, other={other}, {dt:.0f}s")
    if Ns:
        print("   N histogram", {n: Ns.count(n) for n in sorted(set(Ns))})
        mins = sorted([r for r in ok if r[k + 1] == min(Ns)],
                      key=lambda r: r[k + 4] if r[k + 4] is not None else -1e9)[:8]
        for r in mins:
            print("   lowN:", [round(v, 4) if isinstance(v, float) else v for v in r])
        mr = [r for r in ok if r[k + 4] is not None]
        if mr:
            best = min(mr, key=lambda r: r[k + 4])
            print("   min max_re_at_imzero:", [round(v, 4) if isinstance(v, float) else v for v in best])


if __name__ == "__main__":
    cmd, L = sys.argv[1], int(sys.argv[2])
    if cmd == "grid":
        T, step = float(sys.argv[3]), float(sys.argv[4])
        c = [float(v) for v in sys.argv[5:]] or [0.0] * (L - 3)
        axes = [np.arange(ci - T, ci + T + step / 2, step) for ci in c]
        pts = [list(p) for p in itertools.product(*axes)]
        tag = f"L{L}_T{T:g}_s{step:g}" + ("_c" + "_".join(f"{v:g}" for v in c) if any(c) else "")
        run(L, pts, tag)
    elif cmd == "pts":
        pts = json.load(open(sys.argv[3]))
        run(L, pts, f"L{L}_pts_{sys.argv[3].rsplit('/', 1)[-1].replace('.json', '')}")
