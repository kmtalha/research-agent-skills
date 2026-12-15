---
name: general-research
description: Universal fallback research skill for all topics outside STEM/business/industrial specialists, including history, law, social sciences, policy, education, and general knowledge.
---

# General Research

Handle any topic not covered by a specialized STEM, business, or industrial skill using authoritative, multi-source web retrieval.

## Tool Strategy

1. **`web_search`** — Run targeted English queries (plus local-language queries for regional topics). Prefer primary and institutional domains (e.g., `site:.gov`, `site:.edu`, `site:.org`, official reports, legal texts, historical archives).
2. **`fetch_webpage`** — Deep-read the top 2–4 authoritative pages instead of relying on search snippets alone.
3. **`search_semantic_scholar`** — Use when the question benefits from peer-reviewed humanities, law, policy, or social-science papers.
4. **`fetch_pdf_text`** — Extract key sections from public policy briefs, whitepapers, or legal/government PDFs.

## Research Checklist

* **Cross-Source Corroboration:** Verify key dates, statistics, legal clauses, and claims across at least two independent authoritative sources.
* **Primary Over Secondary:** Prefer official statutes, datasets, institutional reports, and peer-reviewed reviews over blogs or opinion pieces.
* **Balanced Framing:** When experts, historians, or policy analysts disagree, summarize the main viewpoints with linked evidence for each.
* **Freshness:** Note publication dates explicitly, especially for fast-moving policy, legal, or socioeconomic topics.

## Output

Hand off findings to `fact-check-report` using the standard 5-section research report template, with clickable `[Title](URL)` citations for every factual claim.
