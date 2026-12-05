"""Reproduction gate: our code must reproduce known results of arXiv:1403.1622 before any search."""
import sys

import mpmath as mp

from gcb import C_D, admissible_affine, gtilde, gtilde4, keyhole_contour, winding

ok = True


def check(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(f"[{'PASS' if cond else 'FAIL'}] {name} {info}")


# 1. C_4 = pi/24
check("C_4 = pi/24", abs(C_D(4) - mp.pi / 24) < 1e-25, mp.nstr(C_D(4), 15))

# 2. IR system reproduces the minimal coefficients
b4, null4, a4f = admissible_affine(4, 3)
exp_b4 = [x / mp.sqrt(6) for x in (4, -36, 64, -32)]
check("4D minimal b_n", max(abs(x - y) for x, y in zip(b4, exp_b4)) < 1e-20, [mp.nstr(x, 10) for x in b4])
a4 = a4f(b4)
check("4D minimal a = -4/sqrt6", abs(a4 + 4 / mp.sqrt(6)) < 1e-20, mp.nstr(a4, 12))
b2, _, a2f = admissible_affine(2, 2)
a2 = a2f(b2)
check("2D minimal (a,b) = (-2; 4,-8,4)", abs(a2 + 2) < 1e-20 and max(abs(x - y) for x, y in zip(b2, (4, -8, 4))) < 1e-20,
      [mp.nstr(a2, 8)] + [mp.nstr(x, 8) for x in b2])

# 3. Quadrature vs 2D closed form  g~ = -Z e^{Z/2} E_2(Z/2)
for Z in (mp.mpc(0.7, 0), mp.mpc(2, 3), mp.mpc(-5, 1e-25), mp.mpc(-5, -1e-25), mp.mpc(10, -4)):
    exact = -Z * mp.exp(Z / 2) * mp.expint(2, Z / 2)
    num = gtilde(Z, a2, b2, 2)
    check(f"2D quadrature vs exact at Z={mp.nstr(Z, 4)}", abs(num - exact) < 1e-15 * max(1, abs(exact)),
          f"|diff|={mp.nstr(abs(num - exact), 3)}")

# 4. Asymptotics in 4D: g~ ~ -Z (small Z), g~ ~ -4/sqrt6 + 32 pi/(sqrt6 Z^2) (large Z)
Zs = mp.mpf("1e-4")
check("4D series vs quadrature at Z=2+3i", abs(gtilde4(mp.mpc(2, 3), a4, b4) - gtilde(mp.mpc(2, 3), a4, b4, 4)) < 1e-15)
check("4D IR: g~(Z)/(-Z) -> 1", abs(gtilde4(Zs, a4, b4) / (-Zs) - 1) < 1e-2, mp.nstr(gtilde4(Zs, a4, b4) / (-Zs), 8))
Zl = mp.mpf(400)
uv = -4 / mp.sqrt(6) + 32 * mp.pi / (mp.sqrt(6) * Zl ** 2)
check("4D UV asymptotic", abs(gtilde4(Zl, a4, b4) - uv) < 1e-4, f"{mp.nstr(gtilde4(Zl, a4, b4), 12)} vs {mp.nstr(uv, 12)}")

# 5. Zero counts by the argument principle: minimal 2D -> 0, minimal 4D -> 2
g2exact = lambda z: -z * mp.exp(z / 2) * mp.expint(2, z / 2)
for D, f, expected in ((2, g2exact, 0), (4, lambda z: gtilde4(z, a4, b4), 2)):
    w = winding(f, keyhole_contour(mp.mpf(60), mp.mpf("1e-3")))
    check(f"{D}D minimal: zeros off Z=0 (argument principle)", abs(w - expected) < 0.05, f"winding={mp.nstr(w, 6)} expected {expected}")

print("GATE", "PASSED" if ok else "FAILED")
sys.exit(0 if ok else 1)
