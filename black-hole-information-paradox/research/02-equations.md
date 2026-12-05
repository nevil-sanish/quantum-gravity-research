# 02 — Key equations, each checked against a fetched source

Units are ħ = c = k_B = 1 unless stated otherwise. `P/` means `papers/` in this sub-project, and `../papers/` means the parent folder's. Line numbers refer to the `.md` (LaTeX) copy.

## Hawking temperature and Bekenstein–Hawking entropy (textbook)
- **Hawking temperature:** T_H = κ/2π. For Schwarzschild, κ = 1/(4GM), so T_H = ħc³/(8πGMk_B).
- **Entropy:** S_BH = A/(4Għ) = 4πGM²/ħ (with c = k_B = 1).
- **Evaporation:** Stefan–Boltzmann scaling gives dM/dt ∝ −1/(G²M²), so the lifetime is t_evap ∝ G²M³. The greybody-factor-dependent prefactor (Page 1976) is not in the repo.

These are standard, and re-deriving them is not progress. The original Hawking 1975 paper is paywalled and not in the repo.

## Page's average subsystem entropy (Page 1993; proved later)
- `P/1993-page-average-entropy-subsystem/…md:45`: for a random pure state in dimension mn with m ≤ n,

      S_{m,n} = Σ_{k=n+1}^{mn} 1/k − (m−1)/(2n) ≈ ln m − m/(2n)   (for 1 ≪ m ≤ n).

- In the paper this is a *conjecture* (line 10). It was later proved (Foong–Kanno 1994; Sánchez-Ruiz 1995; Sen 1996). **Gate-1 trap: it is not open.**

## Page curve and Page time (Page 1993)
- **Source:** `P/1993-page-information-in-bh-radiation/`.
- **Unitary evaporation:** the entanglement entropy of the radiation is S_rad(t) ≈ min(S_thermal,rad(t), S_BH(t)).
- **Page time:** the time at which the two cross. For a 4D Schwarzschild black hole this happens after about half of the initial S_BH has been radiated, at roughly t_Page ~ (a fixed O(1) fraction) × t_evap.
- **Information release:** information starts coming out at around the Page time.

## Hayden–Preskill (2007)
- **Source:** `P/2007-hayden-preskill-mirrors/`. Its text is from pdftotext, so equations may be garbled.
- **Result:** past the Page time, a k-qubit diary thrown into the black hole can be decoded from the radiation once the black hole has emitted slightly more than k qubits. The time this takes is governed by the scrambling time, t_scr ~ (β/2π) log S_BH, as later argued by Sekino–Susskind.
- **Status:** known for the Haar-random model. **Gate-1 trap.**

## Mathur's small-corrections theorem (2009)
- **Source:** `P/2009-mathur-information-paradox-pedagogical/…md`, lines 724–875.
- **Assumption:** the state of the newly created pair (b_{n+1}, c_{n+1}) is within ε of the leading-order Hawking pair state.
- **Result:**
  - The entanglement entropy of the radiation grows at each step: S_{N+1} > S_N + ln 2 − 2ε (line 861).
  - The proof uses strong subadditivity together with S(c_{n+1}) > ln 2 − ε (lines 828 and 848). Line 848 has S(c_{n+1}) ≥ ln 2 − 2ε² + O(ε³).
- **Consequence:** small corrections cannot produce a Page curve. Order-one corrections at the horizon are needed.

## Island / QES formula
- **Quantum extremal surface prescription (Engelhardt–Wall 2014,** `P/2014-engelhardt-wall-quantum-extremal-surfaces/`**):**

      S(B) = min ext_Q [Area(Q)/4G_N + S_bulk(Σ_B)]

- **Island rule (AHMST 2019, `P/2019-ahmst-replica-wormholes-entropy/…md:977`; AMMZ 2019):**

      S(ρ_R) = ext_Q [Area(Q)/4G_N + S(ρ̃_{I∪R})]

  Take the minimum over the extrema. The island I is the region bounded by Q.
  - Before the Page time, the dominant saddle has no island, and S grows (the Hawking answer).
  - After the Page time, an island just behind the horizon dominates, and S ≈ S_BH(t), which decreases. The result is the Page curve.

## Replica-wormhole derivation (PSSY 2019; AHMST 2019)
- Tr ρ_R^n is computed by a gravitational path integral over n replicas.
- Besides the disconnected (Hawking) saddle, there are *replica wormholes* that connect the replicas.
- Analytic continuation in n → 1 of the replica-symmetric saddle gives the QES condition.
- **PSSY:** in a JT + EOW-brane model with k states, Tr ρ_R^n becomes a resolvent problem. The Page curve follows exactly, and so does the smooth transition between the two regimes.
- **Sources:** `P/2019-pssy-replica-wormholes-interior/` and `P/2019-ahmst-replica-wormholes-entropy/`.
