---
name: research-router
description: Routes any research query to the matching domain skill, enforces dual-language (Bangla/Banglish/English) search and reporting rules, and chains deep-research-loop and fact-check-report.
---

# Research Router

Orchestrate all-topic live research by pairing one or more domain skills with the core research and verification workflows.

## 1. Dual-Language Rule (Mandatory)

1. **Detect User Language:** Identify whether the prompt is in **Bangla**, **Banglish** (Bengali written in Latin script), or **English**.
2. **Search in English:** Always translate non-English concepts into precise **English** keywords before calling scientific, patent, or web MCP tools (`search_arxiv`, `search_semantic_scholar`, `search_pubmed`, `lookup_pubchem`, `web_search`). For regional or local topics, run an additional local-language `web_search`.
3. **Respond in User Language:** Deliver the final synthesis and saved report in clear **Bangla** for Bangla or Banglish prompts, and in **English** for English prompts. Keep technical terms, equations, and proper nouns accurate (include English terms in parentheses where helpful in Bangla reports).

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

## 3. Execution Chain

1. Load the selected domain skill(s) from `skills/domains/<domain>/SKILL.md`.
2. Execute the 5-step investigation protocol in `skills/workflows/deep-research-loop/SKILL.md`.
3. Verify every claim and format the final deliverable using `skills/workflows/fact-check-report/SKILL.md`.
4. Never fabricate citations or rely on memory when live MCP tools can retrieve primary evidence.
