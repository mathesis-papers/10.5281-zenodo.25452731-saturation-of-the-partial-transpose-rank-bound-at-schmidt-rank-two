# Saturation of the partial-transpose rank bound at Schmidt rank two: resolving Wang and Chen's open problem

**Authors:** Haobo Ma, Wenlin Zhang

We answer Wang and Chen's open problem (§ VI, p. 20 of arXiv:2508.18644v1) by computing the rank defect on pairs of Kronecker blocks for rectangular complex matrices of Schmidt rank two. Partial transpose doubles the rank exactly when both coefficient pairs have vertical concatenation rank twice their horizontal rank, or both have the reverse ratio. A signed count of singular blocks characterizes rank preservation, both for a given partner and for all partners.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25452732](https://doi.org/10.5281/zenodo.25452732)
- Concept DOI: [https://doi.org/10.5281/zenodo.25452731](https://doi.org/10.5281/zenodo.25452731)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [wang-chen-2025-schmidt-rank-two-partial-transpose-saturation](https://mathesis-omega-research.apps.chrono-ai.fun/papers/wang-chen-2025-schmidt-rank-two-partial-transpose-saturation?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Saturation of the partial-transpose rank bound at Schmidt rank two: resolving Wang and Chen's open problem. Mathesis, version 1. https://doi.org/10.5281/zenodo.25452732

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/28852ad1cf0b664b4e580578b8ab27b13751276c/D5/S3/Quantum/Entanglement/PartialTransposeSaturation/Classification.lean#L669) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/28852ad1cf0b664b4e580578b8ab27b13751276c/D5/S3/Quantum/Entanglement/PartialTransposeSaturation/Classification.lean#L669) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/28852ad1cf0b664b4e580578b8ab27b13751276c/D5/S3/Quantum/Entanglement/PartialTransposeSaturation/Classification.lean#L669) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
