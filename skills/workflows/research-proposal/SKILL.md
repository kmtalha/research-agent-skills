---
name: research-proposal
description: Drafts rigorous BSc/MSc thesis proposals, PhD application research plans, and grant proposals grounded in live literature gaps, clear methodology, milestone timelines, and DOI-verified BibTeX audited by scripts/audit_paper.py.
---

# Research & Thesis Proposal Writer

Create defensible, supervisor- and committee-ready research proposals grounded in real, live-verified literature gaps.

## 1. Intake & Scope

Clarify or infer from the prompt:
* **Proposal Type:** BSc/MSc Thesis Proposal, PhD Application Research Plan, or Research Grant Proposal.
* **Domain & Duration:** e.g., 6 months (BSc), 1–2 years (MSc), 3–4 years (PhD).
* **Output Language:** Bangla for Bangla/Banglish prompts unless the user asks for an English academic proposal.

## 2. Live Literature & Citation Integrity

1. Run `deep-research-loop` with `search_openalex`, `search_arxiv`, `search_semantic_scholar`, or `search_pubmed` to identify **concrete, recent gaps** (last 3–5 years plus seminal foundations).
2. Use stable Pandoc/BibTeX citekeys (`[@authorYear]`) throughout the working draft and resolve real DOIs with `get_bibtex` into `reports/<topic_slug>-proposal.bib`.
3. Never invent prior work, preliminary results, or DOIs. Mark any unavailable pilot numbers as `[PENDING: pilot study]`.

## 3. Proposal Structure

1. **Title & Abstract** — Problem, concrete gap, proposed approach, and expected impact.
2. **Background & Problem Statement** — Why the problem matters now, backed by verified statistics and citations.
3. **Specific Research Questions / Hypotheses** — 2–4 measurable, testable questions.
4. **Literature Review & Gap Matrix** — Focused synthesis plus a comparative table (`Study | Method | Strength | Unresolved Gap`).
5. **Proposed Methodology & Evaluation Plan** — Study design, datasets/materials, baselines, statistical/quantitative metrics, and ablation/validation plan.
6. **Feasibility, Timeline & Resources** — Milestone table (`Phase | Deliverable | Target Window`), required compute/lab tools, and ethics/IRB considerations if applicable.
7. **Risks & Mitigation** — Concrete technical/data risks and fallback plans.
8. **Expected Contributions & Verified References** — Clear academic/practical deliverables plus verified references.

## 4. Save & Executable Audit

1. Save to `reports/<topic_slug>-proposal.md` and `reports/<topic_slug>-proposal.bib`.
2. Run `python scripts/audit_paper.py reports/<topic_slug>-proposal.md --bib reports/<topic_slug>-proposal.bib` and fix any missing citekeys or broken links before delivery.
