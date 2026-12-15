---
name: deep-research-loop
description: Executes the 5-step deep research workflow: query planning in English, parallel MCP source gathering, full-text deep reading, fact-checking, and saving the final Markdown report.
---

# Deep Research Loop

Follow this 5-step loop for every research request routed from `research-router`.

## Step 1: Plan Sub-Questions (English Keywords)

* Break the user's request into 3–5 concrete sub-questions covering definitions/mechanisms, quantitative evidence/benchmarks, competing viewpoints, and practical limitations.
* Translate all non-English queries into sharp **English** search keywords for MCP tools. If the topic has a local/regional dimension (e.g., Bangladesh policy or local market), add 1–2 local-language `web_search` queries.

## Step 2: Gather Sources in Parallel

* Invoke the domain skill's recommended MCP tools (`search_arxiv`, `search_semantic_scholar`, `search_pubmed`, `lookup_pubchem`, `web_search`) in parallel across sub-questions.
* Aim for diverse, primary sources (papers, official docs, filings, patents, institutional reports) rather than repeating one query.

## Step 3: Deep-Read Top Sources

* Never synthesize a deep report from titles or search snippets alone.
* Call `fetch_webpage` on the top 2–4 HTML sources and `fetch_pdf_text` on the top 1–3 open-access PDFs/papers to extract exact data, tables, equations, and methodology.
* If a key source is behind a paywall or fails to load, record the exact limitation rather than guessing its contents.

## Step 4: Cross-Check Claims

* Apply `skills/workflows/fact-check-report/SKILL.md`:
  * Attach an inline clickable `[Title](URL)` link from actual MCP tool output to every factual claim and metric.
  * Cross-check contested or surprising numbers across at least two sources.
  * Remove any unsupported claim.

## Step 5: Save & Deliver Report

* Write the final report in the user's detected language (Bangla for Bangla/Banglish prompts; English for English prompts) using the 5-section template from `fact-check-report`.
* Save the Markdown file to `reports/<topic_slug>.md` (lowercase ASCII slug with hyphens, e.g., `reports/solid-state-batteries-2026.md`).
* If a Google Docs/Drive Workspace MCP is connected and the user requested cloud export, optionally save a copy there too.
