# 01 — The information paradox: what it is and how it developed

Status of this note: a summary written from general knowledge. Every formula is checked against fetched sources in `02-equations.md`, which gives file paths. Papers are cited by local path only after the fetch agent has verified their arXiv ID.

## The problem in one paragraph
A black hole formed from a pure quantum state emits Hawking radiation. In Hawking's semiclassical calculation (QFT on a fixed collapsing background, with back-reaction treated adiabatically), the radiation is exactly thermal, and its entanglement with the interior partners grows monotonically. When the hole evaporates completely, the radiation would be in a mixed state. That is a pure → mixed evolution, which contradicts unitarity. Hence the question:

> Is the final state of the radiation pure? If it is, where does Hawking's calculation fail, and how does the information get out?

## Timeline (to be cross-checked against papers as they land)
- **1974/75 Hawking:** black holes radiate thermally at T_H = ħc³/(8πGMk_B). *(Paywalled; not in the repo.)*
- **1976 Hawking, "Breakdown of predictability":** pure → mixed. *(Paywalled.)*
- **1993 Page:** if evaporation is unitary, the radiation's entanglement entropy must follow the **Page curve**. It rises, then turns over near the time when about half the entropy has been emitted (the **Page time**), then falls back to 0. Page's "average entropy of a subsystem" result supplies the random-state input.
- **1993–94 't Hooft / Susskind–Thorlacius–Uglum:** holography and black-hole complementarity. Susskind 1994 is at `../papers/1994-susskind-world-as-hologram/`.
- **1996 Strominger–Vafa:** a microscopic count reproduces S_BH = A/4G for some extremal black holes (`../papers/1996-strominger-vafa-bh-entropy/`). Evidence for a unitary microscopic description.
- **1997–98 AdS/CFT:** black holes in AdS are dual to thermal states of a unitary CFT. This is strong *indirect* evidence that information is preserved, but it does not say *how* the semiclassical calculation fails.
- **2001 Maldacena, eternal AdS black holes:** the decay of correlators as a small version of the paradox (`../papers/2001-maldacena-eternal-black-holes/`).
- **2005 Hawking concedes:** information is preserved (`../papers/2005-hawking-information-loss/`).
- **2007 Hayden–Preskill:** an old black hole (past the Page time) returns information thrown into it after roughly the scrambling time, about (β/2π) log S.
- **2009 Mathur, "small corrections theorem":** small corrections to Hawking pair creation cannot purify the radiation. Order-one changes at the horizon are needed, giving rise to fuzzballs.
- **2012 AMPS firewalls:** purity, effective field theory outside the horizon, and a smooth horizon ("no drama") are jointly inconsistent for an old black hole (`../papers/2012-amps-firewalls/`).
- **2012–13 responses:** Papadodimas–Raju state dependence; Maldacena–Susskind ER = EPR; Harlow–Hayden computational complexity.
- **2014 Engelhardt–Wall:** quantum extremal surfaces (QES) generalise Ryu–Takayanagi to include bulk entropy. Ryu–Takayanagi itself is at `../papers/2006-ryu-takayanagi/`.
- **2019 Penington; AEMM:** in evaporating AdS black holes, a new QES appears at the Page time, so the entropy of the black hole follows the Page curve (`../papers/2019-penington-entanglement-wedge/`, `../papers/2019-aemm-entropy-evaporating-bh/`).
- **2019 AMMZ:** the radiation's entropy computed with the **island formula** follows the Page curve.
- **2019 replica wormholes (PSSY; AHMST):** the island formula is derived from the gravitational path integral. New saddles connect the replicas.
- **2020 review, Almheiri et al.:** "The entropy of Hawking radiation" (`../papers/2020-almheiri-et-al-entropy-hawking-radiation/`).
- **2020– :** Marolf–Maxfield baby universes and the ensemble puzzle; Akers–Engelhardt–Harlow–Penington–Vardhan non-isometric codes, a model of the interior; continuing debate (Raju 2020 review; fuzzball critiques).

## What changed in 2019 and what did not
- **Settled (in the semiclassical gravitational path integral, with the replica trick):**
  - The fine-grained entropy of the radiation follows the Page curve. This uses the island rule, S(R) = min ext [Area(∂I)/4G + S_bulk(R ∪ I)].
  - This holds explicitly in JT gravity plus a bath, in 2D models, and in higher-dimensional doubly-holographic set-ups.
- **Not settled:**
  - The *mechanism*: which microscopic process carries the information, and how the radiation's state differs from thermal at finite G.
  - Whether replica wormholes imply an ensemble average (the factorisation puzzle).
  - The interior: firewall or not, and state dependence versus non-isometric codes.
  - Islands in genuinely asymptotically flat 4D black holes, and in massive or long-range gravity (there are debates about islands and massless gravitons).
  - The final stage of evaporation at the Planck scale.

See `03-settled-vs-open.md` (written after the paper fetch) and `09-precise-statement.md`.
