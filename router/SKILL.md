---
name: research-router
description: Routes any research, proposal, thesis/paper writing, slide deck, or peer-review query to the matching domain and workflow skills while enforcing dual-language (Bangla/Banglish/English) live MCP search rules.
---

# Research Router

Orchestrate all-topic live research, proposals, academic writing, presentation decks, and peer-review critique by pairing domain skills with the right workflow.

## 1. Dual-Language Rule (Mandatory)

1. **Detect User Language:** Identify whether the prompt is in **Bangla**, **Banglish** (Bengali written in Latin script), or **English**.
2. **Search in English:** Always translate non-English concepts into precise **English** keywords before calling scientific, patent, or web MCP tools (`search_arxiv`, `search_openalex`, `search_semantic_scholar`, `search_pubmed`, `lookup_pubchem`, `get_bibtex`, `web_search`). For regional or local topics, run an additional local-language `web_search`.
3. **Respond in User Language:** Deliver the final synthesis and saved output in clear **Bangla** for Bangla or Banglish prompts, and in **English** for English prompts (unless the user explicitly asks for an English journal/IEEE paper or English slides from a Bangla prompt). Keep technical terms, equations, and proper nouns accurate.

## 2. Domain Routing Table

| Topic / Intent | Primary Domain Skill |
| :--- | :--- |
| AI, ML, LLMs, algorithms, systems, software, CS benchmarks | `ai-cse-research` |
| Theoretical/experimental physics, astrophysics, quantum, mechanics | `physics-research` |
| Molecules, reactions, synthesis, materials chemistry, chemical safety | `chemistry-research` |
| Molecular biology, genetics, clinical/biomedical studies, ecology | `biology-research` |
| Market sizing (TAM/SAM/SOM), competitors, unit economics, strategy | `business-research` |
| Patents, manufacturing, standards (ISO/IEEE/ASTM), R&D feasibility | `industrial-rd` |
| History, law, policy, education, social sciences, or any other topic | `general-research` |

*For interdisciplinary queries, activate up to two domain skills together.*

## 3. Workflow Mode Selection

| User Goal | Workflow Chain |
| :--- | :--- |
| Deep research, comparison, or literature synthesis | `deep-research-loop` → `fact-check-report` |
| BSc/MSc thesis proposal, PhD plan, or grant proposal | `deep-research-loop` → `research-proposal` → `scripts/audit_paper.py` |
| Journal/conference paper, systematic review, or thesis chapter | `deep-research-loop` → `academic-paper-writer` → `scripts/audit_paper.py` |
| Seminar, conference, or thesis-defense slides (`.pptx`) | `research-slides` → `scripts/md_to_pptx.py` |
| Critique, audit, or improve an existing paper/thesis draft | `peer-review-critique` (with live MCP citation checks) |

## 4. Core Rule

Never fabricate citations, DOIs, or experimental results when live MCP tools can retrieve primary evidence.
