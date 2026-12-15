---
name: fact-check-report
description: Enforces strict citation verification with clickable source URLs, transparent paywall/gap flagging, and the 5-section Professional Research Report Template.
---

# Fact-Check & Report Standard

Every research output must pass these verification rules and follow the 5-section report template below.

## Strict Verification Rules

1. **Verified URLs Only:** Every factual claim, statistic, benchmark, equation source, and paper summary must include an inline clickable Markdown link `[Title](URL)` pointing to a URL actually returned by an MCP tool in this session.
2. **Zero Fabrication:** Never invent DOIs, arXiv IDs, PubMed IDs, patent numbers, citation counts, author lists, or quotes. If a detail was not retrieved, omit it or mark it as unverified.
3. **Paywall & Access Transparency:** If only an abstract or snippet was accessible (paywall, PDF extraction failure, or blocked page), state that explicitly (e.g., *"abstract only — full text paywalled"*) and do not extrapolate methods or results.
4. **Separate Facts from Estimates:** Clearly tag any calculated or modeled figures (such as bottom-up TAM estimates) as estimates with explicit formulas.
5. **Language Match:** Keep section headings and prose in the user's language (Bangla for Bangla/Banglish; English for English) while preserving exact source titles and URLs.

## Professional Research Report Template

Use this exact 5-section structure for every final report (both in chat and saved to `reports/<topic_slug>.md`):

```markdown
# <Report Title>

## 1. Executive Summary
Concise 3–5 bullet headline findings with the strongest inline citations `[Title](URL)`.

## 2. Research Scope & Sources Queried
- **Scope:** Questions investigated and timeframe/constraints.
- **Databases & Tools Queried:** Exact MCP tools used (`search_arxiv`, `search_pubmed`, `web_search`, etc.) and core English search queries run.

## 3. Detailed Findings & Comparative Data Table
Structured synthesis organized by sub-question, including at least one comparative Markdown table (metrics, methods, properties, competitors, or evidence levels) with inline `[Title](URL)` citations.

## 4. Limitations, Gaps & Conflicting Evidence
Transparent list of conflicting studies, preprint-only findings, small sample sizes, paywalled full texts, and unanswered sub-questions.

## 5. Verified References
1. [Source Title](https://verified-url-from-tool) — Author/Org, Year (access note if abstract-only/paywalled)
```
