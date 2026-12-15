# Research Agent Skills (`research-agent-skills`)

[![CI](https://github.com/kmtalha/research-agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/kmtalha/research-agent-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](mcp-server/requirements.txt)
[![MCP Compatible](https://img.shields.io/badge/MCP-Stdio%20Server-brightgreen.svg)](mcp-server/research_mcp.py)

An open **Agent Skills + MCP Tools** repository for an **All-Topic AI Research, Thesis, Slides & Peer-Review Team**—built for **Google Antigravity**, **Claude Code**, **Claude Desktop**, **Cursor**, and any standard MCP client using free public research APIs with **no API keys required**.

## Architecture & Workflow

```mermaid
flowchart TD
    Q["User Prompt / Draft (Bangla · Banglish · English)"] --> R["research-router (Language & Mode Detection)"]
    R --> D["7 Domain Specialists (AI/CSE · Physics · Chemistry · Biology · Business · Industrial R&D · General)"]
    D --> L["deep-research-loop (English Search Plan · Parallel Retrieval · Full-Text Read)"]
    L --> M["9 Free Live MCP Tools (arXiv · OpenAlex · Semantic Scholar · PubMed · PubChem · BibTeX · Web/Patents · HTML · PDF)"]
    M --> A["fact-check-report -> reports/topic.md"]
    M --> P["research-proposal -> reports/topic-proposal.md + .bib"]
    M --> B["academic-paper-writer -> reports/topic-paper.md + .bib + results.csv"]
    P --> AU["scripts/audit_paper.py (Executable Citation & Placeholder Audit)"]
    B --> AU
    R --> S["research-slides -> scripts/md_to_pptx.py -> Editable .pptx"]
    R --> C["peer-review-critique -> Reviewer #2 Audit + Verified Citations"]
```

## Highlights

* **All-Topic Research Team:** 6 specialist domain skills (**AI/CSE**, **Physics**, **Chemistry**, **Biology**, **Business**, **Industrial R&D**) plus a universal `general-research` fallback for any other subject (History, Law, Policy, Education, Social Sciences).
* **Complete Academic Lifecycle:** Deep reports (`fact-check-report`), BSc/MSc/PhD proposals (`research-proposal`), reporting-checklist-bound journal/thesis drafts with results ledgers and DOI-resolved `.bib` (`academic-paper-writer`), editable PowerPoint `.pptx` defense decks (`research-slides`), and Reviewer #2 manuscript audits (`peer-review-critique`).
* **Executable Citation & Placeholder Auditor (`scripts/audit_paper.py`):** Code-level verification reconciling every in-text citekey (`[@key]`, `\cite{key}`) against `.bib` entries and flagging unresolved `[INSERT YOUR RESULT]` placeholders or empty links.
* **9 Free Live MCP Tools (Zero API Keys):** `arXiv`, `OpenAlex` (250M+ works), `Semantic Scholar`, `PubMed`, `PubChem`, `DOI BibTeX Resolver`, `DuckDuckGo Web/Patent Search`, `HTML Reader`, and `PDF Reader`.
* **Dual-Language Intelligence (Auto-Detect):** Understands **Bangla**, **Banglish**, and **English** prompts—translates scientific queries to English for live database search and delivers the final output in your language.

## Quick Install

Install the skills into your agent workspace:

```bash
npx skills add kmtalha/research-agent-skills -y
```

Or clone this repository directly and run the 1-command MCP setup below.

## 1-Command MCP Setup

```bash
# Google Antigravity (default)
python scripts/setup_mcp.py

# Claude Desktop, Cursor, or all installed clients
python scripts/setup_mcp.py --client claude
python scripts/setup_mcp.py --client cursor
python scripts/setup_mcp.py --client all
```

This creates `.venv`, installs `mcp-server/requirements.txt`, and merges the `research-tools` server into your chosen client's MCP config file. (Use `--skip-install` to register another client after `.venv` is already built.)

**Refresh Your Client:**
* **Google Antigravity:** Open **Additional Options (`...`) → MCP Servers → Refresh**.
* **Claude Desktop:** Restart Claude Desktop.
* **Cursor:** Open **Settings → MCP → Refresh**.

> Prefer manual setup? Copy [`mcp-server/mcp_config.example.json`](mcp-server/mcp_config.example.json) into your client's MCP config and set the absolute paths to `.venv/Scripts/python.exe` (Windows) or `.venv/bin/python` (macOS/Linux) and `mcp-server/research_mcp.py`.

## Skills Catalog (14 Skills)

| Layer | Skill | Purpose |
| :--- | :--- | :--- |
| Router | `research-router` | Detects language & task mode, routes to domain skills, chains workflows |
| Domain | `ai-cse-research` | arXiv, Semantic Scholar, GitHub/HF benchmarks & architecture analysis |
| Domain | `physics-research` | arXiv, INSPIRE-HEP/NASA ADS, dimensional & numerical verification |
| Domain | `chemistry-research` | PubChem molecular properties, PubMed literature, reaction & safety checks |
| Domain | `biology-research` | PubMed, bioRxiv/NCBI/UniProt, study design & evidence appraisal |
| Domain | `business-research` | TAM/SAM/SOM sizing, competitor benchmarks, unit economics, SWOT |
| Domain | `industrial-rd` | Google Patents prior art, ISO/IEEE/ASTM standards, scale-up feasibility |
| Domain | `general-research` | Universal fallback for History, Law, Policy, Education & all other topics |
| Workflow | `deep-research-loop` | 5-step loop: plan → parallel search → deep-read → fact-check → save |
| Workflow | `fact-check-report` | Zero-fabrication citations & 5-section Professional Research Report |
| Workflow | `research-proposal` | BSc/MSc/PhD/grant proposals with gap matrix, timeline & verified `.bib` |
| Workflow | `academic-paper-writer` | IMRaD/IEEE/APA/Thesis drafts, PRISMA/CLAIM/STROBE checklists, results ledger & `.bib` |
| Workflow | `research-slides` | Grounded academic/defense slide decks exported to editable `.pptx` |
| Workflow | `peer-review-critique` | Reviewer #2 manuscript audit with missing-citation live verification |

## MCP Tools (`mcp-server/research_mcp.py`)

* `search_arxiv` — Preprints, abstracts, and PDF URLs from arXiv.
* `search_openalex` — 250M+ cross-domain scholarly works with DOIs, citation counts, and open-access PDF links.
* `search_semantic_scholar` — Academic papers with citation counts and abstracts.
* `search_pubmed` — Peer-reviewed biomedical, biology, and chemistry records via NCBI E-utilities.
* `lookup_pubchem` — Molecular formula, weight, IUPAC name, SMILES, and PubChem link.
* `get_bibtex` — Verified BibTeX entries resolved directly from DOIs via `doi.org`.
* `web_search` — Free DuckDuckGo search with retry/backoff for web, business, and patent queries.
* `fetch_webpage` — Clean HTML text extraction with boilerplate stripping.
* `fetch_pdf_text` — In-memory PDF text extraction with page and character limits.

## CLI Utilities

```bash
# Validate all 14 SKILL.md frontmatter files
python scripts/validate_skills.py

# Audit a manuscript or proposal against its BibTeX file
python scripts/audit_paper.py reports/my-paper.md --bib reports/my-paper.bib

# Convert a Markdown slide deck into an editable PowerPoint (.pptx)
python scripts/md_to_pptx.py reports/my-slides.md reports/my-slides.pptx
```

## Example Prompts

### English
* **AI/CSE:** `"Compare GRPO vs PPO vs DPO for LLM reasoning post-training using recent arXiv and OpenAlex papers."`
* **Research Proposal:** `"Write a 2-year MSc thesis proposal on low-resource Bangla medical NLP with a literature gap matrix, timeline, and verified .bib file."`
* **Paper Draft + Audit:** `"Write an IEEE-style Literature Review on federated learning in medical imaging, export verified BibTeX, and run scripts/audit_paper.py."`
* **Editable Defense Slides:** `"Turn reports/my-paper.md into a 12-slide thesis defense presentation and export an editable .pptx file."`
* **Peer Review:** `"Critique my draft abstract and methodology section like Reviewer #2 and check if I missed key 2024–2026 papers."`
* **Chemistry / Business / R&D:** `"Look up Remdesivir on PubChem and PubMed"` · `"Estimate TAM/SAM/SOM for agritech in South Asia"` · `"Analyze Google Patents prior art for solid-state battery separators."`

### বাংলা / Banglish
* **AI/CSE:** `"LLM reasoning-er jonno GRPO ar PPO-er moddhe kon algorithm beshi effective? Recent paper theke compare koro."`
* **থিসিস প্রপোজাল:** `"Bangla fake news detection niye ekta MSc thesis proposal, timeline table ar real .bib reference baniye dao."`
* **পেপার + অডিট:** `"Medical image segmentation-e Vision Transformer niye IEEE Literature Review ar real BibTeX baniye audit_paper.py diye verify koro."`
* **ডিফেন্স স্লাইড (`.pptx`):** `"Amar research report theke ekta 12-slide thesis defense PowerPoint (.pptx) baniye dao, speaker notes soho."`
* **ড্রাফট রিভিউ:** `"Amar thesis-er Introduction ar Methodology draft ta Reviewer #2-er moto review kore weak point ar missing paper gulo dekhiye dao."`
* **Chemistry / Business:** `"Paracetamol-er formula, mechanism ar liver toxicity PubChem o PubMed theke dao."` · `"বাংলাদেশে ই-কমার্স লজিস্টিকস মার্কেটের সাইজ ও ইউনিট ইকোনমিক্স বিশ্লেষণ করো।"`

## License

MIT License — see [LICENSE](LICENSE).
