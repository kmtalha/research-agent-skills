---
name: academic-paper-writer
description: Drafts publication-grade thesis chapters, literature reviews, and journal/conference papers (IMRaD, IEEE, APA, Springer) bound to reporting checklists, results ledgers, DOI-resolved BibTeX (.bib), and executable citation audits via scripts/audit_paper.py.
---

# Academic Paper & Thesis Writer

Draft structured, submission-ready academic manuscripts and thesis chapters grounded strictly in verified literature and user-supplied experimental results.

## 1. Zero-Fabrication & Academic Integrity Rules

1. **Verified Literature Only:** Every cited paper must come from live MCP tools (`search_openalex`, `search_arxiv`, `search_semantic_scholar`, `search_pubmed`). Never invent authors, years, venues, DOIs, or quotes.
2. **Stable Citekeys & Verified BibTeX:** Use stable Pandoc/BibTeX citekeys (`[@authorYear]`) during drafting and call `get_bibtex` on real DOIs to build `reports/<topic_slug>.bib`. For arXiv-only preprints without DOIs, format `@misc` from the exact retrieved arXiv URL and date—never fabricate a DOI.
3. **Results-First & Results Ledger (Zero Fake Data):** Never invent lab measurements, survey counts, accuracy metrics, p-values, or ablation tables for the user's own study.
   * When the user provides raw results/logs/tables, log every load-bearing number in `reports/<topic_slug>-results.csv` (`claim_id,metric,value,source_artifact,notes`) and draft Results strictly from that ledger.
   * If experiments are not yet run, insert explicit placeholders: `[INSERT YOUR EXPERIMENTAL RESULT HERE]`.
4. **Original Synthesis:** Synthesize across multiple papers in clear academic prose rather than copying abstracts verbatim.

## 2. Reporting Checklists (Bind by Study Type)

Select and follow the matching reporting standard automatically:
* **Systematic / Scoping Review:** PRISMA 2020 / PRISMA-ScR (search strings, date window, inclusion/exclusion criteria, screening counts).
* **Medical AI / Clinical Prediction:** CLAIM 2024 or TRIPOD+AI (cohort split, external validation, leakage controls, calibration).
* **Observational / Biomedical Study:** STROBE (population, confounders, bias mitigation, effect sizes + CIs).
* **AI / ML / CS Empirical Paper:** ML Reproducibility Checklist (datasets, splits, seeds, hardware/compute budget, fair baselines, ablations).

## 3. Manuscript Structure

1. **Title & Abstract** — Concise problem, method/scope, key finding/contribution (or placeholder if pre-experiment), and 4–6 keywords.
2. **Introduction** — Background, concrete research gap backed by live citations, research questions/objectives, and summary of contributions.
3. **Literature Review & Comparative Matrix** — Thematic synthesis plus a Markdown **Literature Review Matrix** (`Study & Year | Method | Dataset / Sample | Key Result | Limitation / Gap`).
4. **Methodology** — Reproducible study design, equations/algorithms, evaluation metrics, datasets/protocols, and threats-to-validity controls.
5. **Results & Discussion** — User-supplied empirical results mapped to `reports/<topic_slug>-results.csv` and analyzed critically against baselines (or marked `[INSERT YOUR EXPERIMENTAL RESULT HERE]`).
6. **Limitations, Future Work & Conclusion** — Honest caveats, scope boundaries, and next steps.
7. **References** — Formatted in the requested style (IEEE `[1]` or APA `(Author, Year)`) with clickable verified URLs/DOIs.

## 4. Saved Deliverables, Executable Audit & Submission Checklist

1. Save the manuscript draft to `reports/<topic_slug>-paper.md`, verified BibTeX to `reports/<topic_slug>.bib`, and (when empirical results exist) `reports/<topic_slug>-results.csv`.
2. Run the executable auditor before finishing:
   ```bash
   python scripts/audit_paper.py reports/<topic_slug>-paper.md --bib reports/<topic_slug>.bib
   ```
   Resolve any missing citekeys, duplicate BibTeX keys, or broken links reported by the auditor (note: intentional `[INSERT YOUR EXPERIMENTAL RESULT HERE]` markers for pre-experiment drafts will be flagged so the user knows what remains to fill in).
3. Follow the user's language (English by default for international journals, or Bangla if the user requests a Bangla thesis/article).
4. **Before Journal/Conference Submission:** Remind the author to verify every cited link/number, transfer the draft into the venue's official Word/LaTeX template, and include a brief AI-assistance disclosure statement where required by the publisher (e.g., IEEE, Springer, Elsevier).
