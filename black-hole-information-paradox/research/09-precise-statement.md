# 09 — The information paradox stated as precise sub-questions

**Setting:** a black hole forms from a pure state |ψ⟩ and evaporates completely. R(t) is the radiation, B(t) is the remaining black hole, and S(·) is the von Neumann entropy.

## P0 — unitarity, the master question (R7 of the parent project)
Is the map |ψ⟩ ↦ ρ_R(t → ∞) unitary? Equivalently, is S(ρ_R(∞)) = 0 for every pure initial state?

## P1 — Page curve, the necessary condition
If P0 holds and the dynamics is "generic", then S(R(t)) ≈ min(S_th(R(t)), S_BH(B(t))), up to O(1) corrections. **Status:** follows from typicality, and is not open as a kinematic statement.

## P2 — semiclassical derivation
Does the gravitational path integral give S(R(t)) through the island formula S(R) = min ext_I [A(∂I)/4G + S_bulk(R ∪ I)]?
- **Status:** yes in 2D/JT and in doubly-holographic models (2019).
- **Open:**
  - asymptotically flat 4D with greybody factors (O8);
  - the full boundary with no bath (O4);
  - Rényi entropies (O3).

## P3 — the state, not just the entropy
Which microscopic correlations purify R, and can the S-matrix be computed? (O1, O2.) There is no finite precise formulation yet.

## P4 — the interior
Is the horizon smooth for an old black hole? (Firewall, state dependence, non-isometric codes: O5.)

## P5 — quantitative no-go and consistency bounds (finite-dimensional and certifiable)
- **P5a, small corrections (Mathur 2009):** if each emission step is ε-close to the Hawking pair state, then S_{N+1} − S_N ≥ ln 2 − δ(ε). The bound proved is δ = 2ε. What is the optimal δ(ε)?
- **P5b, holographic or quantum-corrected entropy inequalities:** the constraints that any RT/QES entropy assignment must satisfy (O6). These bound which Page curves are possible for multi-party radiation.

The attack is chosen from P2–P5 in `10-roadmap-and-path-log.md` (step 2). P5 is the only family whose core is finite-dimensional.
