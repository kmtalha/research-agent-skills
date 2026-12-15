# Research Agent Skills (`research-agent-skills`)

[![CI](https://github.com/kmtalha/research-agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/kmtalha/research-agent-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](mcp-server/requirements.txt)
[![MCP Compatible](https://img.shields.io/badge/MCP-Stdio%20Server-brightgreen.svg)](mcp-server/research_mcp.py)

An open **Agent Skills + MCP Tools** repository for an **All-Topic AI Research, Thesis & Peer-Review Team**—built for **Google Antigravity**, **Claude Code**, **Claude Desktop**, **Cursor**, and any standard MCP client using free public research APIs with **no API keys required**.

> **New to GitHub or coding?** Read the step-by-step beginner guide in simple Bangla: **[সহজ ইউজার গাইড (`USER_GUIDE.md`)](USER_GUIDE.md)**

## Architecture & Workflow

```mermaid
flowchart TD
    Q["User Prompt / Draft (Bangla · Banglish · English)"] --> R["research-router (Language & Mode Detection)"]
    R --> D["7 Domain Specialists (AI/CSE · Physics · Chemistry · Biology · Business · Industrial R&D · General)"]
    D --> L["deep-research-loop (English Search Plan · Parallel Retrieval · Full-Text Read)"]
    L --> M["9 Free Live MCP Tools (arXiv · OpenAlex · Semantic Scholar · PubMed · PubChem · BibTeX · Web/Patents · HTML · PDF)"]
    M --> A["fact-check-report -> reports/topic.md"]
    M --> B["academic-paper-writer -> reports/topic-paper.md + .bib"]
    R --> C["peer-review-critique -> Reviewer #2 Audit + Verified Citations"]
```

## Highlights

* **All-Topic Research Team:** 6 specialist domain skills (**AI/CSE**, **Physics**, **Chemistry**, **Biology**, **Business**, **Industrial R&D**) plus a universal `general-research` fallback for any other subject (History, Law, Policy, Education, Social Sciences).
* **Full Academic Lifecycle:** Covers deep literature research (`fact-check-report`), thesis/journal manuscript drafting with real DOI-resolved `.bib` citations (`academic-paper-writer`), and Reviewer #2 manuscript critique (`peer-review-critique`).
* **9 Free Live MCP Tools (Zero API Keys):** `arXiv`, `OpenAlex` (250M+ works), `Semantic Scholar`, `PubMed`, `PubChem`, `DOI BibTeX Resolver`, `DuckDuckGo Web/Patent Search`, `HTML Reader`, and `PDF Reader`.
* **Dual-Language Intelligence (Auto-Detect):** Understands **Bangla**, **Banglish**, and **English** prompts—translates scientific queries to English for live database search and delivers the final output in your language.
* **Strict Fact-Checking:** Enforces verified clickable `[Title](URL)` links, DOI-verified BibTeX, transparent paywall flagging, and zero fabricated citations or experimental results.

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

## Skills Catalog (12 Skills)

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
| Workflow | `academic-paper-writer` | IMRaD/IEEE/APA/Thesis drafts, Literature Review Matrix & verified `.bib` |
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

## Example Prompts

### English
* **AI/CSE:** `"Compare GRPO vs PPO vs DPO for LLM reasoning post-training using recent arXiv and OpenAlex papers."`
* **Thesis / Paper Draft:** `"Write an IEEE-style Literature Review and Literature Matrix on federated learning in medical imaging, and export verified BibTeX to reports/."`
* **Peer Review:** `"Critique my draft abstract and methodology section like Reviewer #2 and check if I missed key 2024–2026 papers."`
* **Physics:** `"Summarize current experimental bounds on axion dark matter from arXiv and PDG/INSPIRE-HEP."`
* **Chemistry:** `"Look up Remdesivir on PubChem and synthesize its mechanism of action and key safety findings from PubMed."`
* **Biology:** `"Review peer-reviewed clinical trial evidence on CRISPR base editing for sickle cell disease."`
* **Business:** `"Estimate the TAM/SAM/SOM and benchmark top competitors for AI-powered agritech in South Asia."`
* **Industrial R&D:** `"Analyze recent Google Patents prior art and ISO standards for solid-state lithium-metal battery separators."`
* **General:** `"Compare the EU AI Act risk tiers with current US federal AI governance policies."`

### বাংলা / Banglish
* **AI/CSE:** `"LLM reasoning-er jonno GRPO ar PPO-er moddhe kon algorithm beshi effective? Recent paper theke compare koro."`
* **থিসিস / পেপার লেখা:** `"Medical image segmentation-e Vision Transformer niye ekta IEEE format Literature Review ar real BibTeX (.bib) file baniye dao."`
* **ড্রাফট রিভিউ:** `"Amar thesis-er Introduction ar Methodology draft ta Reviewer #2-er moto review kore weak point ar missing paper gulo dekhiye dao."`
* **Chemistry:** `"Paracetamol-er molecular formula, IUPAC name, mechanism ar liver toxicity niye PubChem o PubMed theke verified report dao."`
* **Biology:** `"ডায়াবেটিসের চিকিৎসায় GLP-1 agonist ওষুধগুলোর ক্লিনিক্যাল ট্রায়াল ফলাফল ও পার্শ্বপ্রতিক্রিয়া বিশ্লেষণ করো।"`
* **Business:** `"বাংলাদেশে ই-কমার্স লজিস্টিকস মার্কেটের বর্তমান সাইজ, প্রধান প্রতিযোগী ও ইউনিট ইকোনমিক্স বিশ্লেষণ করো।"`
* **Industrial R&D:** `"Solar microgrid inverter-er jonno latest patent ar IEC standard niye R&D feasibility report banao."`

## Validate Skills

Verify all 12 `SKILL.md` frontmatter files at any time:

```bash
python scripts/validate_skills.py
```

## License

MIT License — see [LICENSE](LICENSE).
