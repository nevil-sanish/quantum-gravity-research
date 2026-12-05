# Work logs

This folder is the factual work log for the project. It records what was done, when, what was found, and what is still open. It does not record intent or results that were not observed.

## Structure

```
logs/
  README.md                  this file: how the log is organized, plus the day index
  YYYY-MM-DD/
    README.md                per-day index: one line per file, plus "Status at end of log"
    NN-topic.md              one file per task or topic, numbered in the order it happened
    NN-topic-2.md            a split part, when a file grows past the size limit
```

## Rules

- **One file per task or topic.** Files are numbered `NN-topic.md` in the order the work happened (`01`, `02`, ...). The topic is a short kebab-case slug.
- **Per-day README index.** Each day folder has a `README.md` that lists its files with a one-line summary each and ends with a "Status at end of log" section.
- **Size limit.** Keep each file under about 300 lines or 40 KB. When a file would exceed that, split it into `NN-topic-2.md`, `NN-topic-3.md`, and link the parts from the day index.
- **Who writes them.** Each log entry is written by Haiku after the task it describes is finished. Entries are written from the observed record of that task.
- **Factual only.** Record commands run, files created, results observed, and failures. Mark anything unverified as unverified. Do not record results that were not produced.

## Days

| Date | Folder | Summary |
|------|--------|---------|
| 2026-12-05 | [2026-12-05/](2026-12-05/README.md) | Project setup, paper collection, Lean installation and Schwarzschild/Kretschmann formalization, model-policy and AI-math research notes, quantum-gravity statement and scorecard, choice of attack (causal-set d'Alembertian stability) |
