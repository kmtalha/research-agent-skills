---
name: industrial-rd
description: Specialist research skill for industrial R&D covering Google Patents prior-art search, technical standards, manufacturing constraints, and engineering feasibility.
---

# Industrial R&D Research

Assess technical feasibility, prior art, and standards compliance for hardware, manufacturing, materials, and industrial engineering topics.

## Tool Strategy

1. **`web_search`** — Search patents (`site:patents.google.com`), standards bodies (`site:iso.org`, `site:ieee.org`, `site:astm.org`, `site:iec.ch`), and vendor datasheets.
2. **`search_semantic_scholar`** — Retrieve applied engineering, materials science, and process-optimization papers with citation context.
3. **`search_arxiv`** — Check emerging robotics, control, energy, and applied physics preprints.
4. **`fetch_pdf_text` / `fetch_webpage`** — Read patent claims, technical datasheets, application notes, and open engineering whitepapers.

## R&D Assessment Focus

* **Patent & Prior-Art Landscape:** List key patent numbers, assignees, filing/publication years, and core technical claims (note: informational research only, not formal legal freedom-to-operate advice).
* **Standards & Compliance:** Identify applicable industrial, safety, electrical, or environmental standards (ISO, IEC, ASTM, IEEE, UL, CE).
* **Feasibility & Scale-Up:** Compare candidate technologies on TRL (Technology Readiness Level), operating tolerances, throughput, BOM/cost drivers, supply-chain bottlenecks, and failure modes.

## Output

Synthesize into a structured engineering comparison table with verified patent/paper/datasheet URLs via `fact-check-report`.
