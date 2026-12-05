# Cloud session setup (dependencies are not in the repo)

1. Read `CLAUDE.md`, then `STATE.md`.
2. Python: `python3 -m venv computations/.venv && computations/.venv/bin/pip install mpmath python-flint numpy`
3. Lean:
   - `curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh | sh -s -- -y --default-toolchain none`
   - then `export PATH=$HOME/.elan/bin:$PATH`
   - then `cd lean/QuantumGravity && lake exe cache get && lake build`
   - the BH sub-project's Lean project is under `black-hole-information-paradox/lean/BHInfo` and builds the same way.
4. Kaggle: the cloud session has **no Kaggle credentials** (they are local only; never commit them). Add a Kaggle API token as a secret or environment variable in the cloud environment, or run compute in the cloud sandbox with the limits from `CLAUDE.md`.
5. Large regenerable data such as `contour_R*.json` and `cut_basis.npz` is committed, so the scans can resume.
