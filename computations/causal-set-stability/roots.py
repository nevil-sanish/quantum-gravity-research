"""Independent zero finder: Newton from a grid of seeds in the cut plane, deduplicated.
Usage: python roots.py L t1 [t2 ...]   (t = free extra-layer coefficients b_4.., or 'inf:k' for the
pure null direction k, i.e. the |t| -> infinity limit)."""
import sys

import mpmath as mp

from gcb import admissible_affine, gtilde4

mp.mp.dps = 30
L = int(sys.argv[1])
bs, null, af = admissible_affine(4, L)
if sys.argv[2].startswith("inf"):
    k = int(sys.argv[2].split(":")[1])
    b = list(null[k])  # the a -> a_v, b -> v direction alone
else:
    t = [mp.mpf(x) for x in sys.argv[2:]]
    b = [x + sum(ti * v[i] for ti, v in zip(t, null)) for i, x in enumerate(bs)]
a = af(b)
f = lambda z: gtilde4(z, a, b)
roots = []
seeds = [mp.mpc(r * mp.cos(th), r * mp.sin(th)) for r in (0.5, 2, 5, 12, 25, 50, 100, 200, 350)
         for th in [mp.pi * (k / 12.0 - 0.5) * 1.9 for k in range(13)]]
for s in seeds:
    try:
        z = mp.findroot(f, s, tol=1e-20, maxsteps=60)
    except Exception:
        continue
    if abs(z) < 1e-6 or abs(f(z)) > 1e-15 or (mp.re(z) < 0 and abs(mp.im(z)) < 1e-12):
        continue  # trivial zero, failure, or on the cut (excluded from the open region)
    if all(abs(z - r) > 1e-8 * max(1, abs(z)) for r in roots):
        roots.append(z)
print(f"L={L} args={sys.argv[2:]} a={mp.nstr(a, 6)} b0={mp.nstr(b[0], 6)}  zeros found: {len(roots)}")
for r in sorted(roots, key=abs):
    print("   ", mp.nstr(r, 10))
