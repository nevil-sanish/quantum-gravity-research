import mpmath as mp, sys
from ds_gcb import V, VH, basis
from gcb import basis_values
mp.mp.dps = 40
print("V check u small: VH(1e-2)/(pi u^4/24) =", mp.nstr(VH(mp.mpf('0.01'))/(mp.pi*mp.mpf('0.01')**4/24), 12))
for Z in (mp.mpf("0.5"), mp.mpc(-2, 1)):
    flat = basis_values(Z, 4, 3)[1:]
    for h in (0, mp.mpf("1e-3"), mp.mpf("0.05")):
        B = basis(Z, h, 3)
        print("Z", mp.nstr(Z, 4), "h", h, [mp.nstr(x / y, 10) for x, y in zip(B, flat)], flush=True)
