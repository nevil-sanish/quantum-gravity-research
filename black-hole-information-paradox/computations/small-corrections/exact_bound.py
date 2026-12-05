"""Exact (all-epsilon) version of Mathur's small-corrections chain, Bell-pair basis.
b = ||Lambda2||^2, z = <Lambda1|Lambda2>, |z|^2 <= b(1-b).
S(p) = h(lam_minus), lam_minus = (1 - sqrt(1-4(b(1-b)-|z|^2)))/2
S(c) = h(1/2 + Re z)       (S1,S2 = Bell states (00 +- 11)/sqrt2)
SSA: S(b,b_{n+1}) - S(b) >= S(c) - S(p).
"""
import numpy as np
h = lambda x: 0.0 if x <= 0 or x >= 1 else -x*np.log(x)-(1-x)*np.log(1-x)
def lam_minus(b, r): return (1-np.sqrt(max(0.0, 1-4*(b*(1-b)-r*r))))/2
def exact(eps):
    b = eps*eps
    rs = np.linspace(0, np.sqrt(b*(1-b)), 4001)
    return min(h(0.5+r)-h(lam_minus(b, r)) for r in rs)
for eps in [0.01, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
    print(f"eps={eps:4} exact={exact(eps):+.5f}  mathur ln2-2eps={np.log(2)-2*eps:+.5f}  "
          f"naive ln2-2h(eps^2)={np.log(2)-2*h(eps*eps):+.5f}  h(eps^2)<eps? {h(eps*eps)<eps}")
from scipy.optimize import brentq
print("eps* where h(eps^2)=eps:", brentq(lambda e: h(e*e)-e, 0.1, 0.7))
print("eps where exact bound hits 0:", brentq(lambda e: exact(e), 0.05, 0.7071))
