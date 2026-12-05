"""Check ASS 1403.1622 App. dampFluct identity for the L=5 candidate:
sum_n bt_n x^n/n! e^{-x} == eps * sum_m b_m (eps x)^m/m! e^{-eps x}, bt_n = eps(1-eps)^n sum_m C(n,m) b_m (eps/(1-eps))^m.
Equality of kernels => smeared mean operator = Box at rho_eff = eps*rho => g~ unchanged as a function of Z."""
from mpmath import mp, mpf, sqrt, binomial, factorial, exp
mp.dps = 50
s6 = sqrt(6)
b = [mpf(-3)/64 + 4/s6, mpf(-253)/64 - 36/s6, mpf(137)/4 + 64/s6, mpf(-345)/4 - 32/s6, mpf(86), mpf(-30)]
for eps in [mpf('0.5'), mpf('0.1'), mpf('0.01')]:
    worst = 0
    for x in [mpf(v) for v in ('0.3', '2', '10', '50')]:
        lhs = mp.nsum(lambda n: eps*(1-eps)**int(n)*sum(binomial(int(n), m)*b[m]*(eps/(1-eps))**m for m in range(6))*x**int(n)/factorial(int(n)), [0, mp.inf])*exp(-x)
        rhs = eps*sum(b[m]*(eps*x)**m/factorial(m) for m in range(6))*exp(-eps*x)
        worst = max(worst, abs(lhs-rhs)/max(abs(rhs), mpf(10)**-30))
    print(f"eps={float(eps)} max rel err {float(worst):.2e}", flush=True)
