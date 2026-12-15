---
name: ai-cse-research
description: Specialist research skill for AI, machine learning, and computer science covering literature retrieval, algorithm comparison, benchmarks, and architecture synthesis.
---

# AI & CSE Research

Conduct rigorous computer science and AI investigations backed by live papers, citation impact, and open-source implementations.

## Tool Strategy

1. **`search_arxiv`** — Retrieve recent preprints (cs.AI, cs.LG, cs.CL, cs.CV, cs.DC, cs.SE) and PDF links.
2. **`search_semantic_scholar`** — Check citation counts to distinguish seminal foundational papers from recent unvetted preprints.
3. **`web_search`** — Locate official repositories, model cards, and leaderboards (`site:github.com`, `site:huggingface.co`, `site:paperswithcode.com`).
4. **`fetch_pdf_text` / `fetch_webpage`** — Read methodology, ablation tables, hyperparameters, and benchmark protocols directly from top papers and docs.

## Analysis Focus

* **Architecture & Algorithm Comparison:** Compare complexity (time/space/FLOPs), training/inference trade-offs, and key inductive biases in a structured table.
* **Benchmark Hygiene:** Report exact datasets, evaluation metrics, hardware/compute budget, and whether results are zero-shot, few-shot, or fine-tuned.
* **Reproducibility:** Note whether official code, weights, and datasets are publicly available.
* **Preprint Caveat:** Explicitly mark arXiv-only results as non-peer-reviewed unless confirmed at a peer-reviewed venue.

## Output

Verify all numbers and benchmark URLs via `fact-check-report` and format with a comparative metrics table.
