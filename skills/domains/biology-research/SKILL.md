---
name: biology-research
description: Specialist research skill for biology and biomedical sciences using PubMed, Semantic Scholar, bioRxiv, NCBI, and UniProt to evaluate study design, sample size, and peer-reviewed evidence.
---

# Biology & Biomedical Research

Evaluate biological mechanisms and clinical/preclinical literature with strict attention to study design and evidence quality.

## Tool Strategy

1. **`search_pubmed`** — Primary source for peer-reviewed biomedical, genetic, pharmacological, and clinical literature.
2. **`search_semantic_scholar`** — Track high-impact reviews, meta-analyses, and citation counts.
3. **`web_search`** — Search preprints and curated databases (`site:biorxiv.org`, `site:medrxiv.org`, `site:ncbi.nlm.nih.gov`, `site:uniprot.org`, `site:clinicaltrials.gov`).
4. **`fetch_pdf_text` / `fetch_webpage`** — Read methods, inclusion criteria, statistical endpoints, and effect sizes directly from open-access full texts.

## Evidence Appraisal Checklist

* **Study Hierarchy:** Distinguish systematic reviews/RCTs from observational studies, animal/in-vitro models, and unrefereed preprints (`bioRxiv`/`medRxiv`).
* **Study Rigor:** Record model organism or cohort, sample size ($n$), control groups, blinding/randomization, primary endpoints, and effect sizes with $p$-values or confidence intervals.
* **Biological Specificity:** Verify gene/protein identifiers, pathways, and species context before generalizing findings to humans.
* **Medical Disclaimer:** For clinical or health topics, present evidence objectively without giving personal medical diagnoses or prescriptions.

## Output

Compile evidence tables and verified citations via `fact-check-report`, flagging paywalled abstracts transparently.
