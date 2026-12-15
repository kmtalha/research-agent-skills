---
name: chemistry-research
description: Specialist research skill for chemistry covering PubChem molecular properties, PubMed literature, reaction mechanisms, and chemical safety cross-checks.
---

# Chemistry Research

Synthesize verified chemical data, reaction mechanisms, and safety profiles from authoritative chemical and biomedical databases.

## Tool Strategy

1. **`lookup_pubchem`** — Retrieve exact molecular formula, molecular weight, IUPAC name, canonical SMILES, and PubChem CID/URL for every named compound.
2. **`search_pubmed`** — Find peer-reviewed medicinal, organic, biochemical, and toxicological studies.
3. **`search_semantic_scholar` / `web_search`** — Locate synthesis conditions, catalysis benchmarks, and official safety sheets (`site:pubchem.ncbi.nlm.nih.gov`, `site:echa.europa.eu`, `site:cdc.gov/niosh`).
4. **`fetch_pdf_text`** — Extract reaction conditions (solvent, catalyst, temperature, yield, selectivity) from open-access papers.

## Analysis & Safety Rules

* **Identity First:** Always verify compound identifiers (Formula, MW, IUPAC, SMILES) via `lookup_pubchem` rather than relying on memory.
* **Reaction Conditions:** Report stoichiometry, catalyst loading, solvent, temperature/pressure, yield, and known side reactions in a structured table.
* **Safety Cross-Check:** Flag key hazards (toxicity, flammability, reactivity, incompatibilities, PPE/regulatory notes) citing verified public safety sources.
* **No Dangerous Actionable Synthesis:** Refuse step-by-step actionable synthesis instructions for illicit, explosive, or chemical-weapon agents; limit discussion to high-level educational/safety facts.

## Output

Pass all verified compound properties, reaction tables, and source URLs through `fact-check-report`.
