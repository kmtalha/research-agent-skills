# Research Agent Skills (`research-agent-skills`)

An open **Agent Skills + MCP Tools** repository for an **All-Topic AI Research Team** built for **Google Antigravity**, **Claude Code**, **Claude Desktop**, **Cursor**, and any standard MCP client—using free public research APIs with **no API keys required**.

## Highlights

* **All-Topic Coverage:** 6 specialist domain skills (**AI/CSE**, **Physics**, **Chemistry**, **Biology**, **Business**, **Industrial R&D**) plus a universal `general-research` fallback for any other subject (History, Law, Policy, Education, Social Sciences).
* **Live Evidence Retrieval:** 7 free, no-API-key MCP tools (`arXiv`, `Semantic Scholar`, `PubMed`, `PubChem`, `DuckDuckGo Web/Patent Search`, `HTML Reader`, `PDF Reader`).
* **Dual-Language Intelligence (Auto-Detect):** Understands **Bangla**, **Banglish**, and **English** prompts—translates scientific queries to English for live tool search and writes the final report in your language.
* **Strict Fact-Checking:** Enforces verified clickable `[Title](URL)` citations, transparent paywall notes, and a consistent 5-section research report saved to `reports/<topic_slug>.md`.

## Quick Install

Install the skills into your agent workspace:

```bash
npx skills add kmtalha/research-agent-skills -y
```

Or clone this repository directly and run the 1-command MCP setup below.

## 1-Command MCP Setup

```bash
python scripts/setup_mcp.py
```

This creates `.venv`, installs `mcp-server/requirements.txt`, and merges the `research-tools` server into your Antigravity `mcp_config.json` (`~/.gemini/config/mcp_config.json`).

**Final Step in Google Antigravity:**
Open **Additional Options (`...`) → MCP Servers → Refresh** to load the 7 `research-tools` tools.

> **Using Claude Desktop, Claude Code, Cursor, or another MCP client?** Copy the `research-tools` entry from [`mcp-server/mcp_config.example.json`](mcp-server/mcp_config.example.json) into your client's MCP config file (e.g., `claude_desktop_config.json`, `.cursor/mcp.json`, or `.mcp.json`) and update the absolute paths to your `.venv` Python executable (`.venv/Scripts/python.exe` on Windows or `.venv/bin/python` on macOS/Linux) and `mcp-server/research_mcp.py`.

## Skills Catalog

| Layer | Skill | Purpose |
| :--- | :--- | :--- |
| Router | `research-router` | Detects language, routes to domain skill(s), chains workflows |
| Domain | `ai-cse-research` | arXiv, Semantic Scholar, GitHub/HF benchmarks & architecture analysis |
| Domain | `physics-research` | arXiv, INSPIRE-HEP/NASA ADS, dimensional & numerical verification |
| Domain | `chemistry-research` | PubChem molecular properties, PubMed literature, reaction & safety checks |
| Domain | `biology-research` | PubMed, bioRxiv/NCBI/UniProt, study design & evidence appraisal |
| Domain | `business-research` | TAM/SAM/SOM sizing, competitor benchmarks, unit economics, SWOT |
| Domain | `industrial-rd` | Google Patents prior art, ISO/IEEE/ASTM standards, scale-up feasibility |
| Domain | `general-research` | Universal fallback for History, Law, Policy, Education & all other topics |
| Workflow | `deep-research-loop` | 5-step loop: plan → parallel search → deep-read → fact-check → save report |
| Workflow | `fact-check-report` | Zero-fabrication citations & 5-section Professional Research Report Template |

## MCP Tools (`mcp-server/research_mcp.py`)

* `search_arxiv` — Preprints, abstracts, and PDF URLs from arXiv.
* `search_semantic_scholar` — Cross-domain academic papers with citation counts.
* `search_pubmed` — Peer-reviewed biomedical, biology, and chemistry records via NCBI E-utilities.
* `lookup_pubchem` — Molecular formula, weight, IUPAC name, SMILES, and PubChem link.
* `web_search` — Free DuckDuckGo search with retry/backoff for web, business, and patent queries.
* `fetch_webpage` — Clean HTML text extraction with boilerplate stripping.
* `fetch_pdf_text` — In-memory PDF text extraction with page and character limits.

## Example Prompts

### English
* **AI/CSE:** `"Compare GRPO vs PPO vs DPO for LLM reasoning post-training using recent arXiv papers and benchmarks."`
* **Physics:** `"Summarize current experimental bounds on axion dark matter from arXiv and PDG/INSPIRE-HEP."`
* **Chemistry:** `"Look up Remdesivir on PubChem and synthesize its mechanism of action and key safety findings from PubMed."`
* **Biology:** `"Review peer-reviewed clinical trial evidence on CRISPR base editing for sickle cell disease."`
* **Business:** `"Estimate the TAM/SAM/SOM and benchmark top competitors for AI-powered agritech in South Asia."`
* **Industrial R&D:** `"Analyze recent Google Patents prior art and ISO standards for solid-state lithium-metal battery separators."`
* **General:** `"Compare the EU AI Act risk tiers with current US federal AI governance policies."`

### বাংলা / Banglish
* **AI/CSE:** `"LLM reasoning-er jonno GRPO ar PPO-er moddhe kon algorithm beshi effective? Recent paper theke compare koro."`
* **Physics:** `"কোয়ান্টাম এরর কারেকশনের (Quantum Error Correction) সাম্প্রতিক অগ্রগতি এবং প্রধান চ্যালেঞ্জগুলো নিয়ে একটি রিসার্চ রিপোর্ট তৈরি করো।"`
* **Chemistry:** `"Paracetamol-er molecular formula, IUPAC name, mechanism ar liver toxicity niye PubChem o PubMed theke verified report dao."`
* **Biology:** `"ডায়াবেটিসের চিকিৎসায় GLP-1 agonist ওষুধগুলোর ক্লিনিক্যাল ট্রায়াল ফলাফল ও পার্শ্বপ্রতিক্রিয়া বিশ্লেষণ করো।"`
* **Business:** `"বাংলাদেশে ই-কমার্স লজিস্টিকস মার্কেটের বর্তমান সাইজ, প্রধান প্রতিযোগী ও ইউনিট ইকোনমিক্স বিশ্লেষণ করো।"`
* **Industrial R&D:** `"Solar microgrid inverter-er jonno latest patent ar IEC standard niye R&D feasibility report banao."`
* **General:** `"বাংলাদেশের ডিজিটাল ডেটা প্রোটেকশন আইনের খসড়া ও ইউরোপীয় GDPR-এর মধ্যে মূল পার্থক্যগুলো কী?"`

## Validate Skills

Verify all `SKILL.md` frontmatter files at any time:

```bash
python scripts/validate_skills.py
```
