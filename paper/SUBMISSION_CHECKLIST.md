# arXiv submission checklist: stable-4d-gcb

Not submitted. Nothing here has been posted.

- [ ] Compile `stable-4d-gcb.tex` (pdflatex x2); check the bibliography, tables and that no section is empty. (Not compiled yet: no local build was run.)
- [ ] References were opened on arXiv (titles, authors, journal data) for: 1403.1622, 1411.6513, 1903.11544, gr-qc/0703099, 1001.2725, 1305.2588, 1311.1701, 1502.01655, 1510.04665. Re-check once more before submission; Surya's Living Reviews volume/article number is not given in the paper's reference list.
- [ ] Primary category **gr-qc**; cross-list **hep-th**.
- [ ] **Authorship / policy:** the paper's author line is "Claude (Anthropic)". arXiv policy does not accept AI systems as authors, so any submission needs a human submitter who takes full responsibility for the content and decides how AI assistance is disclosed. Whether and how to submit is the human's decision.
- [ ] **Endorsement:** a first-time submitter to gr-qc needs an endorser (a registered author with prior papers in the category). Request endorsement via arXiv's endorsement page.
- [ ] **Send to a causal-set expert before posting**, e.g. an author of ASS, Belenchia-Benincasa-Liberati, Dowker-Glaser, or Surya. Ask specifically: (1) is any stable 4D finite-L member already known; (2) does Saravani-Aslanbeigi 1502.01655 (a stable 4D retarded operator with a delta term and tau^2 kernel) lie inside the ASS family; (3) check the cert.py derivation from eq. (geng).
- [ ] Re-run the novelty screen (INSPIRE citations of 1403.1622, Surya review, GitHub) immediately before submission.
- [ ] Abstract and Limitations state: continuum average only, plane-wave modes only, computer-assisted interval-arithmetic certificate (not a classical proof), series derivation not machine-checked, no discrete-operator or quantum-gravity claim. De Sitter is not claimed or included.
- [ ] No personal name, username, email or repository URL in the source (arXiv account holds contact data).
- [ ] Licence choice on submission (arXiv non-exclusive licence or CC BY).

## Ancillary files (upload with the source)
- `computations/kaggle/arb-certify/cert.py` (Arb certificate; python-flint 0.9.0, state the pin in a README line)
- `lean/QuantumGravity/QuantumGravity/GCBCandidate.lean` (IR rows in Q(sqrt 6))
- Optional: `SlitCriterion.lean`, `GCBMilp8.lean`, `computations/causal-set-stability/gcb.py`
