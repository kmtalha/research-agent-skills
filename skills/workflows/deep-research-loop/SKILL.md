---
name: deep-research-loop
description: "Executes the 5-step deep research workflow: query planning in English, parallel MCP source gathering, full-text deep reading, fact-checking, and saving the final Markdown report or paper draft."
---

# Deep Research Loop

Follow this 5-step loop for every research or academic writing request routed from `research-router`.

## Step 1: Plan Sub-Questions (English Keywords)

* Break the user's request into 3–5 concrete sub-questions covering definitions/mechanisms, quantitative evidence/benchmarks, competing viewpoints, and practical limitations.
* Translate all non-English queries into sharp **English** search keywords for MCP tools. If the topic has a local/regional dimension (e.g., Bangladesh policy or local market), add 1–2 local-language `web_search` queries.

## Step 2: Gather Sources in Parallel

* Invoke the domain skill's recommended MCP tools (`search_arxiv`, `search_openalex`, `search_semantic_scholar`, `search_pubmed`, `lookup_pubchem`, `web_search`) in parallel across sub-questions.
* Use `search_openalex` alongside or as a reliable zero-rate-limit complement to `search_semantic_scholar` for DOIs, citation counts, and open-access PDF links.
* **Multi-Source Fallback:** If a specific paper or title is missing from one database, fall back across `search_openalex` → `search_arxiv` → `search_semantic_scholar` → `search_pubmed` → `web_search`. If the full text is paywalled, ask the user if they have a local PDF to inspect instead of guessing.
* Aim for diverse, primary sources (papers, official docs, filings, patents, institutional reports) rather than repeating one query.

## Step 3: Deep-Read Top Sources

* Never synthesize a deep report from titles or search snippets alone.
* Call `fetch_webpage` on the top 2–4 HTML sources and `fetch_pdf_text` on the top 1–3 open-access PDFs/papers to extract exact data, tables, equations, and methodology.
* For thesis/paper drafts, call `get_bibtex` on verified DOIs to collect authentic `.bib` references.
* If a key source is behind a paywall or fails to load, record the exact limitation rather than guessing its contents.

## Step 4: Cross-Check Claims

* Apply `skills/workflows/fact-check-report/SKILL.md` (or `skills/workflows/academic-paper-writer/SKILL.md` for thesis/journal drafts):
  * Attach an inline clickable `[Title](URL)` link (or numbered/APA citation tied to a verified URL/DOI) from actual MCP tool output to every factual claim and metric.
  * Cross-check contested or surprising numbers across at least two sources.
  * Remove any unsupported claim.

## Step 5: Save & Deliver Output

* Write the final output in the user's detected language (Bangla for Bangla/Banglish prompts; English for English prompts, unless English academic output is explicitly requested).
* Save standard reports to `reports/<topic_slug>.md` (or `reports/<topic_slug>-paper.md` + `reports/<topic_slug>.bib` for academic manuscripts).
* If a Google Docs/Drive Workspace MCP is connected and the user requested cloud export, optionally save a copy there too.
