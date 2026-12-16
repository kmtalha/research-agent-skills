# Research Agent Skills — Free AI Research Agent Skills & MCP Server (`research-agent-skills`)

[![CI](https://github.com/kmtalha/research-agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/kmtalha/research-agent-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](mcp-server/requirements.txt)
[![MCP Compatible](https://img.shields.io/badge/MCP-9%20Free%20Tools-brightgreen.svg)](mcp-server/research_mcp.py)
[![Skills](https://img.shields.io/badge/Agent%20Skills-14%20Included-blueviolet.svg)](#skills-catalog-14-skills)

**Research Agent Skills** is an open-source **AI Research Agent Skills + Model Context Protocol (MCP) Server** suite for **Google Antigravity**, **Claude Code**, **Claude Desktop**, **Cursor**, and any MCP-compatible AI client. It connects your agent to **9 free live research tools** (`arXiv`, `OpenAlex`, `Semantic Scholar`, `PubMed`, `PubChem`, `DOI BibTeX`, `DuckDuckGo Web & Google Patents`, `HTML Reader`, and `PDF Reader`) with **zero API keys required**—supporting deep literature research, BSc/MSc/PhD thesis proposals, IEEE/APA/Springer academic paper drafting, executable BibTeX citation auditing, editable PowerPoint (`.pptx`) defense slides, and Reviewer #2 manuscript critique in **English, Bangla, and Banglish**.

> **Quick Install:** `npx skills add kmtalha/research-agent-skills -y` · **1-Command MCP Setup:** `python scripts/setup_mcp.py`

## Table of Contents

- [Why Research Agent Skills?](#why-research-agent-skills)
- [Architecture & Workflow](#architecture--workflow)
- [Quick Install & 1-Command MCP Setup](#quick-install)
- [Skills Catalog (14 Skills)](#skills-catalog-14-skills)
- [9 Free Live MCP Tools](#mcp-tools-mcp-serverresearch_mcppy)
- [CLI Utilities (Audit, Slides & Validation)](#cli-utilities)
- [Example Prompts (English & Bangla/Banglish)](#example-prompts)
- [FAQ](#faq)
- [Citation & License](#citation--license)

## Why Research Agent Skills?

| Capability | Standard AI Chat | `research-agent-skills` (v3.0) |
| :--- | :--- | :--- |
| **Live Literature & Data** | Relies on static training memory | Queries **9 free live APIs** (arXiv, OpenAlex, Semantic Scholar, PubMed, PubChem, Patents, Web, PDFs) |
| **Citation Integrity** | Prone to hallucinated papers & DOIs | Enforces verified clickable URLs, DOI-resolved `.bib` (`get_bibtex`), and executable `scripts/audit_paper.py` checks |
| **Academic Deliverables** | Unstructured prose | Thesis proposals, IMRaD/IEEE/APA/PRISMA drafts, results ledgers, Reviewer #2 audits, and editable `.pptx` slides |
| **API Cost & Setup** | Often requires paid API keys | **100% free public APIs**, zero API keys, 1-command setup for Antigravity, Claude Desktop, and Cursor |
| **Multilingual Research** | Weaker non-English paper recall | Auto-detects **Bangla / Banglish / English**—searches scientific databases in English and reports in your language |

## Architecture & Workflow

```mermaid
flowchart TD
    Q["User Prompt / Draft (English · Bangla · Banglish)"] --> R["research-router (Language & Mode Detection)"]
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

## Quick Install

Install all 14 Agent Skills into your workspace (works with Antigravity, Claude Code, Cursor, Codex, and Gemini CLI):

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

This creates `.venv`, installs `mcp-server/requirements.txt`, and merges the `research-tools` MCP server into your chosen client's config file. Pass `--skip-install` when registering another client after `.venv` is already built.

**Activate in Your Client:**
* **Google Antigravity:** Open **Additional Options (`...`) → MCP Servers → Refresh**.
* **Claude Desktop:** Restart Claude Desktop.
* **Cursor:** Open **Settings → MCP → Refresh**.

> Prefer manual setup? Copy [`mcp-server/mcp_config.example.json`](mcp-server/mcp_config.example.json) into your client's MCP config and set the absolute paths to `.venv/Scripts/python.exe` (Windows) or `.venv/bin/python` (macOS/Linux) and `mcp-server/research_mcp.py`.

## Skills Catalog (14 Skills)

| Layer | Skill | Purpose |
| :--- | :--- | :--- |
| Router | `research-router` | Detects language & task mode, routes to domain skills, chains workflows |
| Domain | `ai-cse-research` | arXiv, OpenAlex, Semantic Scholar, GitHub/HF benchmarks & architecture analysis |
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
# Validate all 14 SKILL.md YAML frontmatter files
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

## FAQ

**Does Research Agent Skills require any paid API keys?**  
No. All 9 MCP tools (`arXiv`, `OpenAlex`, `Semantic Scholar`, `PubMed`, `PubChem`, `doi.org` BibTeX, `DuckDuckGo`, HTML reader, and PDF reader) use free public endpoints with zero API keys required.

**Which AI coding agents and MCP clients are supported?**  
It works out of the box with **Google Antigravity**, **Claude Code**, **Claude Desktop**, **Cursor**, **Windsurf**, and any standard `stdio` MCP client or Agent Skills-compatible environment.

**How does it prevent hallucinated citations and fake experimental data?**  
Every factual claim requires a verified URL returned by a live MCP tool, BibTeX entries are resolved directly from real DOIs via `get_bibtex`, missing experimental data is marked `[INSERT YOUR EXPERIMENTAL RESULT HERE]` instead of fabricated, and `scripts/audit_paper.py` reconciles all in-text citekeys against `.bib` files.

**Does it support non-English research queries?**  
Yes. It automatically detects **Bangla**, **Banglish**, and **English** prompts—translating scientific search queries into English for maximum recall in global databases and delivering the final report in the user's language.

## Citation & License

* **Cite this project:** Use GitHub's **"Cite this repository"** button (powered by [`CITATION.cff`](CITATION.cff)).
* **Contributing:** See [`CONTRIBUTING.md`](CONTRIBUTING.md).
* **AI Discovery Manifest:** [`llms.txt`](llms.txt)
* **License:** MIT License — see [`LICENSE`](LICENSE).
