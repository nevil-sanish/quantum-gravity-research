"""Random test: state on B (dim dB) x E (dim dE) x pair, pair in span{|00>,|11>} (b'c').
Check S(B b') - S(B) >= 0 (Mathur restricted pair space). Also show a 4-dim pair counterexample."""
import numpy as np
rng = np.random.default_rng(1)
def S(rho):
    w = np.linalg.eigvalsh(rho); w = w[w > 1e-14]; return float(-(w*np.log(w)).sum())
def rdm(psi, dims, keep):
    psi = psi.reshape(dims); n = len(dims)
    tr = [i for i in range(n) if i not in keep]
    m = np.tensordot(psi, psi.conj(), axes=(tr, tr))
    d = int(np.prod([dims[i] for i in keep])); return m.reshape(d, d)
worst = 9; worst4 = 9
for t in range(3000):
    dB, dE = rng.integers(2, 5), rng.integers(2, 6)
    full = rng.normal(size=(dB, dE, 2, 2)) + 1j*rng.normal(size=(dB, dE, 2, 2))
    psi4 = full / np.linalg.norm(full)
    r2 = full.copy(); r2[:, :, 0, 1] = 0; r2[:, :, 1, 0] = 0; psi2 = r2/np.linalg.norm(r2)
    dims = (dB, dE, 2, 2)  # B, E(=M,c), b', c'
    for psi, tag in [(psi2, 2), (psi4, 4)]:
        d = S(rdm(psi, dims, [0, 2])) - S(rdm(psi, dims, [0]))
        if tag == 2: worst = min(worst, d)
        else: worst4 = min(worst4, d)
print(f"restricted span{{00,11}}: min dS = {worst:+.3e}")
print(f"general 4-dim pair:     min dS = {worst4:+.3e}")
