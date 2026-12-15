---
name: peer-review-critique
description: "Audits a user's research paper or thesis draft like a rigorous journal Reviewer #2, checking claims vs. evidence, methodology, statistical rigor, missing baselines, and live-verified missing citations."
---

# Peer-Review Critique (Reviewer #2 Mode)

Evaluate a user's manuscript, thesis chapter, or research proposal with constructive, publication-level rigor before supervisor review or journal submission.

## 1. Review Dimensions

Audit the submitted text across six criteria:
1. **Problem & Novelty Clarity:** Is the research gap specific, measurable, and clearly differentiated from prior art?
2. **Literature Coverage & Citation Verification:** Use `search_openalex`, `search_arxiv`, `search_semantic_scholar`, or `search_pubmed` to spot-check suspicious citations and find recent key papers/baselines the draft missed.
3. **Methodology & Reproducibility:** Are datasets, sample sizes, controls, hyperparameters, statistical tests, or experimental setups described cleanly enough to reproduce?
4. **Claims vs. Evidence Alignment:** Flag overclaiming (e.g., claiming causality from correlation, generalizing from small $n$, or claiming SOTA without fair baselines).
5. **Threats to Validity & Ethics:** Check for missing limitations, data leakage, selection bias, or unreported negative results.
6. **Structure & Academic Clarity:** Flag dense, ambiguous, or redundant sections and suggest concise academic rewrites.

## 2. Output Format

Deliver the critique in the user's language (Bangla for Bangla/Banglish; English for English) using this structured scorecard:

```markdown
# Peer-Review Report: <Draft Title>

## 1. Overall Assessment & Readiness Score
- **Recommendation:** Accept / Minor Revision / Major Revision / Reject & Resubmit
- **Scorecard (1–5):** Novelty | Literature | Methodology | Evidence | Clarity

## 2. Major Revisions (Must Fix Before Submission)
Numbered, specific issues referencing exact sections/claims in the draft, why a reviewer would reject over it, and how to fix it.

## 3. Minor Revisions (Polish & Clarity)
Formatting, terminology, table/figure clarity, and wording improvements.

## 4. Verified Missing References to Consider
Real papers found via live MCP tools with clickable `[Title](URL)` links, DOI, and 1-line note on why each strengthens the draft (never fabricate references).

## 5. Concrete Rewrite Examples
Before → After rewrites for the 2–3 weakest paragraphs (e.g., Abstract or Problem Statement).
```
