# 01: Setup, research notes, and paper collection

Start: about 21:10 IST.

## Goal from user

Research quantum mechanics and general relativity, unify them (quantum gravity), collect papers, and use Lean to verify results in the way recent AI-solved math problems were verified.

## Starting state

The project folder was empty.

## Actions

1. Created the project layout: `README.md`, `research/`, `papers/`, `lean/`.
2. Wrote research notes in `research/`:
   - `01-quantum-mechanics.md`: QM equations historically, from Planck to the Standard Model and QFT in curved spacetime.
   - `02-general-relativity.md`: Einstein equations, Schwarzschild, Kerr, FLRW, ADM, singularity theorems, black-hole thermodynamics.
   - `03-the-conflict.md`: non-renormalizability ('t Hooft–Veltman 1974, Goroff–Sagnotti 1985/86), the problem of time, the information paradox, the Planck scale, and the Donoghue EFT correction 41/(10π) from Bjerrum-Bohr–Donoghue–Holstein 2003.
   - `04-approaches.md`: strings and AdS/CFT, LQG, Wheeler–DeWitt, asymptotic safety, CDT, causal sets, emergent gravity, Penrose collapse, Oppenheim's classical-quantum model.
   - `05-history-einstein-hawking.md`: Einstein's unified field theory combined gravity and electromagnetism, not QM. Hawking's results from 1980, 1988, and 2002.
   - `06-what-lean-can-verify.md`.
3. Downloaded papers with a fetch script. PDFs were converted to `.md`, and arXiv LaTeX source was used where available so equations are exact.
   - 40 arXiv papers, including Maldacena 1997, Witten 1998, Strominger–Vafa 1996, Ryu–Takayanagi 2006, Rovelli–Smolin 1995, Reuter 1996, Eichhorn 2026 review, CDT papers, Surya 2019 (causal sets), Jacobson 1995, Verlinde 2010, Donoghue 1994, Isham 1992, Kiefer, Carlip, Hawking 2005, AMPS 2012, Penington 2019, AEMM 2019, Almheiri et al 2020, Oppenheim 2018, Bose et al 2017, Marletto–Vedral 2017, ADM 1962, Schwarzschild 1916 (translation), Carroll GR notes, BDH 2003, Shaposhnikov–Wetterich 2009, and others.
   - Rovelli–Smolin 1995 was available only as PostScript, so its text was extracted with pdftotext.
   - 't Hooft–Veltman 1974 from Numdam (OCR).
   - Einstein 1915 and 1916 from Wikisource (LaTeX math).
4. Verified DOIs via Crossref and arXiv IDs via the arXiv API.
5. About 21:50 to 22:00: Haiku agents located free legal copies of 12 paywalled classic papers. Downloaded:
   - Heisenberg 1925 (German and English).
   - Born 1926 (German and English).
   - Schrödinger 1926 I and II. Part II is a scan, OCR'd with an English model.
   - Heisenberg 1927 (English).
   - Dirac 1928.
   - Feynman 1948.
   - Penrose 1965 (APS free copy).
   - DeWitt 1967.
   - Bombelli et al 1987 (scan, OCR).
6. Unruh 1976 download failed because of an SSL certificate chain problem. The link was given to the user instead.
7. Total: 55 paper folders.
8. No pirate sites were used.

## Outstanding papers

`papers/TO_DOWNLOAD.md` lists 11 papers still missing:

- Hawking 1975 (Project Euclid; to be opened in the browser).
- Unruh 1976 (link given to user).
- Hawking 1976.
- Bekenstein 1973.
- Hawking 1974.
- Hawking–Penrose 1970.
- Kerr 1963.
- Goroff–Sagnotti (two entries).
- Ashtekar 1986.
- Penrose 1996.

## Result of this step

Literature base and research notes are in place. No new physics result was produced in this step.
