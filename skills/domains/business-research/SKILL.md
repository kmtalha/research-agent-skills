---
name: business-research
description: Specialist research skill for market sizing (TAM/SAM/SOM), competitor benchmarking, unit economics, and SWOT/risk analysis using primary web and filing sources.
---

# Business & Market Research

Produce decision-grade commercial analysis grounded in primary public filings, pricing pages, industry benchmarks, and transparent assumptions.

## Tool Strategy

1. **`web_search`** — Gather market reports, public filings (`site:sec.gov`, investor relations), competitor pricing pages, and verified industry news.
2. **`fetch_webpage`** — Extract exact pricing tiers, feature matrices, customer segments, and reported financials directly from primary sites.
3. **`fetch_pdf_text`** — Read public annual reports, pitch decks, and institutional market briefs.
4. **`search_semantic_scholar`** — Pull empirical management, economics, or consumer-behavior studies where relevant.

## Analysis Framework

* **Market Sizing (TAM / SAM / SOM):** State whether estimates are top-down or bottom-up, show the formula and input assumptions, and cite every base statistic with its publication year.
* **Competitor Benchmarking:** Build a comparison table covering positioning, pricing, key features, distribution channel, and known customer pain points.
* **Unit Economics:** Document revenue per unit, COGS/gross margin, CAC, LTV, payback period, and key sensitivity drivers—clearly labeling sourced numbers vs. modeled estimates.
* **SWOT & Risk Matrix:** Tie every strength, weakness, opportunity, and threat to concrete market evidence rather than generic platitudes.

## Output

Pass all numbers, dates, and URLs through `fact-check-report` and separate verified facts from explicit modeling assumptions.
