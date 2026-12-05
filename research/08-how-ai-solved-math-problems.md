# 08 — How AI + Lean has tackled open math problems (and what we copy)

Researched 2026-12-05. A Haiku web agent did the search. I opened and confirmed every repo link with the GitHub API. I read the Lean FRO statement and both RH repo READMEs myself. Anything not confirmed first-hand is marked *(reported)*.

---

## 1. The Riemann Hypothesis (Nov 2026)

**What happened**
- **20 Nov 2026:** Levent Alpöge released a proof of the Riemann Hypothesis written as a **Lean library of about 17 million lines**, produced with Claude. Release note: https://alpo.ge/remark.pdf
- **21 Nov 2026:** the **Lean FRO and the Mathlib Initiative** issued a joint statement saying they have "full confidence" the proof is correct, and certify both the statement and the proof: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- **25 Nov 2026:** Luke Sernau (Anthropic), working with colleagues and Claude, produced shorter editions: **about 300,000 lines** (readable) and **about 76,000 lines** (compact). Both prove RH and GRH for Dirichlet L-functions.

**Repos**
- **https://github.com/leanprover-community/riemann-hypothesis**: community clean-up. Branches: `original` (the first release), `alpoge` (early clean-up), and `main` (based on the readable edition).
- **https://github.com/lsernau/grh-lean**: the 300k / 76k editions. Lean v4.35.0, Mathlib commit 56a00585. A build takes 1–2 hours on 12 cores / 24 GB.
- https://github.com/homeowmorphism/riemann-hypothesis-original: the original release, unmodified, with a prebuilt cache.
- Independent checking overview: https://math.mit.edu/~drew/grh/ (Andrew Sutherland, MIT).
- Background: https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis

**How they verified it.** These are the four criteria in the Lean FRO statement, taken from Kevin Buzzard's post https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/:
1. **The statement is right.** It is Mathlib's existing, expert-vetted `RiemannHypothesis`. It is not a statement the author wrote.
2. **It compiles.** Dozens of people rebuilt it independently and got the same raw proof export.
3. **It proves that exact statement.**
   - A file `Statements.lean` imports *only* Mathlib and states the theorems.
   - `Challenge.lean` repeats them with `sorry` in place of the proofs.
   - Two independent tools, `comparator` and `con-leche --compare`, confirm the proved theorem is exactly that statement.
4. **The proof is valid.**
   - The exported proof was checked by Lean's kernel, by `nanoda`, `con-leche` and `con-ron`, and by third-party checkers written in other languages.
   - `con-leche` and `con-ron` are formally proven, relative to set theory, never to accept a false proof.
   - Only the standard axioms are used: `propext`, `Quot.sound`, `Classical.choice`.
   - The checks ran on an inert export, so malicious proof code couldn't interfere.

**Honest status**
- The `grh-lean` README itself says: *"The proof has passed machine checks only… No mathematician has read it through, and no paper comes with it."*
- The machine verification is considered airtight. **Human understanding** of why the proof works is still pending.
- *(Reported, via Wikipedia)* The Clay Institute had not ruled on the prize as of 4 Dec 2026.

**How the repo is organized** (worth copying)
- `src/Lib`: background results "known in the literature" that Mathlib lacks.
- `src/New`: the new argument, with folders in proof order.
- `GUIDE.md` gives the reading order and glossary; `INDEX.md` maps each result to its sources; `REFERENCES.md` records which citations were checked against the original.

---

## 2. Erdős problems (2025–26)

- **Erdős #728 (Jan 2026):**
  - GPT-5.2 Pro produced an informal proof, and Harmonic's **Aristotle** formalized it in Lean.
  - Writeup: arXiv **2601.07421**, *"Resolution of Erdős Problem #728: a writeup of Aristotle's Lean proof"*.
  - Problem page: https://www.erdosproblems.com/728 notes the original statement was ambiguous.
- *(Reported)* Similar results exist for #397, #729 and others. Terence Tao's wiki tracks them all: https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems
- Formal statements of open conjectures (Google DeepMind): https://github.com/google-deepmind/formal-conjectures
- Workflow: LLM writes the informal proof, then an AI formalizes it in Lean, then the compiler checks it, then human experts review it. They also check the formal statement matches the intended problem.

## 3. Equational Theories Project (Tao et al., 2024–25)

- Settled all **22 million** implications between 4,694 algebraic laws for magmas, **every one checked in Lean**.
- Large crowdsourced effort: humans plus automated theorem provers, coordinated on a shared dependency graph.
- Repo: https://github.com/teorth/equational_theories. Paper: arXiv **2512.07087**.

## 4. Strong Prime Number Theorem (Math Inc "Gauss", 2025)

- An autoformalization agent completed Tao and Kontorovich's strong-PNT Lean challenge in about three weeks: around 25,000 lines and 1,100 theorems.
- Humans wrote the **blueprint** (the plan of lemmas). Gauss filled in the Lean proofs, iterating against the compiler under supervision.
- Repo: https://github.com/math-inc/strongpnt. Blog: https://www.math.inc/gauss

## 5. Human-led reference project

- **Fermat's Last Theorem**: https://github.com/ImperialCollegeLondon/FLT. Ongoing and blueprint-driven. This is the standard model for organizing a huge formalization.

---

## The common workflow, and how we map it onto quantum gravity

| Step | What they did | Our version |
|---|---|---|
| 1. Literature | Check whether the problem is already solved; gather sources | `research/01–05`, `papers/` ✅ |
| 2. **Fix the exact statement** (draft: `09-precise-qg-statement.md`) | Use an expert-vetted formal statement (Mathlib's `RiemannHypothesis`, formal-conjectures) | **Our hardest gap.** "Unify QM and GR" has no single formal statement. We must write precise target statements (e.g. "theory X reduces to Einstein's equations as ħ→0" and "to the Schrödinger equation as G→0"). Each needs expert review *before* any proof. |
| 3. Informal proof / idea | Written in markdown or LaTeX (AI and/or human) | `research/NN-*.md` notes per idea |
| 4. Blueprint | Split into lemmas with a dependency graph (leanblueprint) | Add a blueprint once we have a candidate idea |
| 5. Formalize | AI writes Lean, iterates against the compiler; split into `Lib` (known results) and `New` (new argument) | `lean/QuantumGravity/`: known physics in `Lib/` (Schwarzschild, uncertainty…), any new idea in `New/` |
| 6. Statement check | `Statements.lean` imports only Mathlib; `Challenge.lean` has the same statements with `sorry`; `comparator` confirms they match | Copy this exactly |
| 7. Proof check | No `sorry`; `#print axioms` shows only standard axioms; independent checkers | `lake build` + `#print axioms` on every main theorem |
| 8. Human review | Experts read it; write an exposition | Physicists must review the *physics* meaning, which Lean cannot judge |

**Key lesson.** Their success rested on step 2: RH has one precise statement that everyone agrees on. Before a solution can be "verified" the way theirs was, our problem needs an agreed formal statement, and writing that statement is research work in itself (see `06-what-lean-can-verify.md`). The first Lean target, Schwarzschild being Ricci-flat (`07-…`), builds the "reduces to GR" check that step 2 will need.
