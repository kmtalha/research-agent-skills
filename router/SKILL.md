---
name: research-router
description: Routes any research, thesis/paper writing, or peer-review query to the matching domain and workflow skills while enforcing dual-language (Bangla/Banglish/English) live MCP search rules.
---

# Research Router

Orchestrate all-topic live research, academic writing, and peer-review critique by pairing domain skills with the right workflow.

## 1. Dual-Language Rule (Mandatory)

1. **Detect User Language:** Identify whether the prompt is in **Bangla**, **Banglish** (Bengali written in Latin script), or **English**.
2. **Search in English:** Always translate non-English concepts into precise **English** keywords before calling scientific, patent, or web MCP tools (`search_arxiv`, `search_openalex`, `search_semantic_scholar`, `search_pubmed`, `lookup_pubchem`, `get_bibtex`, `web_search`). For regional or local topics, run an additional local-language `web_search`.
3. **Respond in User Language:** Deliver the final synthesis and saved output in clear **Bangla** for Bangla or Banglish prompts, and in **English** for English prompts (unless the user asks for an English journal/IEEE paper from a Bangla prompt). Keep technical terms, equations, and proper nouns accurate.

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
| Thesis chapter, literature review matrix, or IEEE/APA/Springer paper draft | `deep-research-loop` → `academic-paper-writer` |
| Critique, audit, or improve an existing paper/thesis draft | `peer-review-critique` (with live MCP citation checks) |

## 4. Core Rule

Never fabricate citations, DOIs, or experimental results when live MCP tools can retrieve primary evidence.
