---
name: physics-research
description: Specialist research skill for theoretical and experimental physics covering arXiv, INSPIRE-HEP, NASA ADS, equation verification, and optional Python numerical checks.
---

# Physics Research

Investigate theoretical, computational, and experimental physics questions with strict mathematical and experimental grounding.

## Tool Strategy

1. **`search_arxiv`** — Search physics categories (`quant-ph`, `hep-th`, `hep-ph`, `cond-mat`, `astro-ph`, `gr-qc`, `physics`) for current and classic papers.
2. **`search_semantic_scholar`** — Measure citation impact and locate peer-reviewed review articles.
3. **`web_search`** — Query domain indexes (`site:inspirehep.net`, `site:ui.adsabs.harvard.edu`, `site:pdg.lbl.gov`, `site:physics.nist.gov`) for particle data, astrophysical catalogs, and physical constants.
4. **`fetch_pdf_text`** — Inspect exact derivations, boundary conditions, experimental setups, and error bars.

## Verification Protocol

* **Units & Dimensions:** Check dimensional consistency and state unit systems explicitly (SI, CGS, natural units $\hbar = c = 1$).
* **Assumptions & Regime of Validity:** Specify approximations (non-relativistic, weak-field, perturbation order, temperature/energy range).
* **Uncertainties:** Quote experimental measurements with reported error bars ($1\sigma$, $3\sigma$, $5\sigma$) and confidence intervals.
* **Numerical Checks:** When requested or helpful for verifying a formula or order-of-magnitude estimate, run a concise Python calculation and state the input constants used.

## Output

Deliver verified derivations, comparison tables (theory vs. experiment), and clickable `[Title](URL)` references via `fact-check-report`.
