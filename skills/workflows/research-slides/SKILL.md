---
name: research-slides
description: Generates grounded, projector-ready academic and thesis-defense presentations as structured Markdown slides with speaker notes and converts them into editable widescreen PowerPoint (.pptx) files via scripts/md_to_pptx.py with zero API keys.
---

# Research & Defense Slide Deck Builder

Turn any research report, paper PDF, or thesis draft into a clean, **fully editable PowerPoint (`.pptx`)** deck—with exact verified numbers, real citations, and speaker notes (zero paid image-generation APIs).

## 1. Fidelity & Anti-Fabrication Rules

1. **Source-Grounded Numbers Only:** Every metric, table entry, equation, and citation on a slide must come directly from the source paper, verified MCP tool output, or the user's own results. Never invent chart values or round away caveats.
2. **Concise Visual Density:** Keep each slide scannable: max **4–5 short bullets** (under ~15 words each) OR a compact **comparative table** (max 4–5 columns, 5 rows). Put full explanations into Speaker Notes (`> Notes: ...`).
3. **Cite on Slide:** Include compact inline citations (e.g., `(Vaswani et al., 2017)` or verified URL on the final References slide).

## 2. Recommended Deck Arc (10–14 Slides)

1. **Title Slide (`# Title`)** — Title, subtitle/author, venue/date.
2. **Motivation & Problem** — Real-world stakes and core challenge.
3. **Research Gap** — What existing methods miss (backed by citations).
4. **Research Questions / Objectives** — 2–3 clear goals.
5. **Literature Comparison Table** — Compact Markdown table comparing top baselines.
6. **Methodology / Architecture** — Step-by-step pipeline or experimental setup.
7. **Key Findings / Results (1–2 slides)** — Verified quantitative table or user experimental results (never fabricated).
8. **Discussion & Limitations** — Trade-offs, caveats, and threats to validity.
9. **Conclusion & Future Work** — 3 takeaway bullets.
10. **Verified References** — Clickable/formatted citations used in the deck.

## 3. Markdown Format & PPTX Export

Separate every slide with `---` on its own line:

```markdown
# Presentation Title
### Subtitle · Author · Date

> Notes: Opening hook and 30-second overview.

---

## Key Findings

- Finding one with exact metric (Author, Year)
- Finding two comparing baseline vs. proposed method

| Method | Metric | Source |
| :--- | :--- | :--- |
| Baseline | 81.2% | Smith et al. (2024) |

> Notes: Walk through the table and highlight the main trade-off.
```

1. Save the deck Markdown to `reports/<topic_slug>-slides.md`.
2. Run `python scripts/md_to_pptx.py reports/<topic_slug>-slides.md reports/<topic_slug>-slides.pptx` (using `.venv` Python if installed there) to generate the editable `.pptx` file.
3. Tell the user the exact `.pptx` path so they can open and customize it in PowerPoint, Google Slides, or LibreOffice.
