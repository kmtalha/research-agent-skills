"""Lean MCP server providing 9 free live research tools over stdio (supports mcp v1 & v2)."""

from __future__ import annotations

import io
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
from typing import Any

import httpx
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
from pypdf import PdfReader

try:
    from mcp.server.fastmcp import FastMCP
except ModuleNotFoundError:
    from mcp.server.mcpserver import MCPServer as FastMCP

mcp = FastMCP("research-tools")

HEADERS = {
    "User-Agent": "research-agent-skills/2.0 (+https://github.com/kmtalha/research-agent-skills)"
}
TIMEOUT = 20.0
ARXIV_NS = {"atom": "http://www.w3.org/2005/Atom"}


def _clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def _reconstruct_openalex_abstract(inverted_index: dict[str, list[int]] | None) -> str:
    if not inverted_index:
        return ""
    positions: list[tuple[int, str]] = []
    for word, idxs in inverted_index.items():
        for idx in idxs:
            positions.append((idx, word))
    positions.sort(key=lambda pair: pair[0])
    return _clean_text(" ".join(word for _, word in positions))


def _http_get(
    url: str,
    *,
    params: dict[str, Any] | None = None,
    extra_headers: dict[str, str] | None = None,
    timeout: float = TIMEOUT,
    retries: int = 1,
) -> httpx.Response:
    headers = {**HEADERS, **(extra_headers or {})}
    last_exc: Exception | None = None
    for attempt in range(retries + 1):
        try:
            with httpx.Client(headers=headers, timeout=timeout, follow_redirects=True) as client:
                resp = client.get(url, params=params)
                if resp.status_code == 429 and attempt < retries:
                    time.sleep(1.5 * (attempt + 1))
                    continue
                resp.raise_for_status()
                return resp
        except Exception as exc:
            last_exc = exc
            if attempt < retries:
                time.sleep(1.0 * (attempt + 1))
    raise last_exc if last_exc else RuntimeError("HTTP request failed")


@mcp.tool()
def search_arxiv(query: str, max_results: int = 5) -> dict[str, Any]:
    """Search arXiv preprints and return title, authors, published date, abstract, and URLs."""
    limit = max(1, min(max_results, 20))
    try:
        resp = _http_get(
            "http://export.arxiv.org/api/query",
            params={"search_query": f"all:{query}", "start": 0, "max_results": limit},
        )
        root = ET.fromstring(resp.text)
        results = []
        for entry in root.findall("atom:entry", ARXIV_NS):
            entry_id = _clean_text(entry.findtext("atom:id", "", ARXIV_NS))
            pdf_url = ""
            for link in entry.findall("atom:link", ARXIV_NS):
                if link.attrib.get("title") == "pdf" or link.attrib.get("type") == "application/pdf":
                    pdf_url = link.attrib.get("href", "")
                    break
            if not pdf_url and "/abs/" in entry_id:
                pdf_url = entry_id.replace("/abs/", "/pdf/") + ".pdf"
            authors = [
                _clean_text(a.findtext("atom:name", "", ARXIV_NS))
                for a in entry.findall("atom:author", ARXIV_NS)
            ]
            results.append(
                {
                    "title": _clean_text(entry.findtext("atom:title", "", ARXIV_NS)),
                    "authors": [a for a in authors if a],
                    "published": _clean_text(entry.findtext("atom:published", "", ARXIV_NS))[:10],
                    "summary": _clean_text(entry.findtext("atom:summary", "", ARXIV_NS)),
                    "url": entry_id,
                    "pdf_url": pdf_url,
                }
            )
        return {"query": query, "count": len(results), "results": results}
    except Exception as exc:
        return {"query": query, "error": f"arXiv search failed: {exc}", "results": []}


@mcp.tool()
def search_openalex(query: str, max_results: int = 5) -> dict[str, Any]:
    """Search OpenAlex (250M+ cross-domain scholarly works) with DOIs, citation counts, and OA PDF URLs."""
    limit = max(1, min(max_results, 20))
    try:
        resp = _http_get(
            "https://api.openalex.org/works",
            params={
                "search": query,
                "per-page": limit,
                "select": (
                    "id,doi,display_name,publication_year,cited_by_count,"
                    "authorships,primary_location,open_access,abstract_inverted_index"
                ),
            },
            retries=2,
        )
        results = []
        for item in resp.json().get("results", []):
            raw_doi = item.get("doi") or ""
            clean_doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", raw_doi).strip()
            primary = item.get("primary_location") or {}
            oa = item.get("open_access") or {}
            authors = [
                (a.get("author") or {}).get("display_name", "")
                for a in (item.get("authorships") or [])[:10]
            ]
            results.append(
                {
                    "title": item.get("display_name", ""),
                    "year": item.get("publication_year"),
                    "authors": [a for a in authors if a],
                    "citation_count": item.get("cited_by_count", 0),
                    "doi": clean_doi,
                    "url": raw_doi or primary.get("landing_page_url") or item.get("id", ""),
                    "pdf_url": primary.get("pdf_url") or oa.get("oa_url") or "",
                    "abstract": _reconstruct_openalex_abstract(item.get("abstract_inverted_index"))[:1500],
                }
            )
        return {"query": query, "count": len(results), "results": results}
    except Exception as exc:
        return {"query": query, "error": f"OpenAlex search failed: {exc}", "results": []}


@mcp.tool()
def search_semantic_scholar(query: str, max_results: int = 5) -> dict[str, Any]:
    """Search Semantic Scholar papers with citation counts and abstracts (no API key required)."""
    limit = max(1, min(max_results, 20))
    try:
        resp = _http_get(
            "https://api.semanticscholar.org/graph/v1/paper/search",
            params={
                "query": query,
                "limit": limit,
                "fields": "title,year,authors,abstract,url,citationCount",
            },
            retries=2,
        )
        data = resp.json()
        results = []
        for item in data.get("data", []):
            results.append(
                {
                    "title": item.get("title", ""),
                    "year": item.get("year"),
                    "authors": [a.get("name", "") for a in item.get("authors", []) if a.get("name")],
                    "abstract": _clean_text(item.get("abstract") or ""),
                    "citation_count": item.get("citationCount", 0),
                    "url": item.get("url", ""),
                }
            )
        return {"query": query, "count": len(results), "results": results}
    except Exception as exc:
        return {"query": query, "error": f"Semantic Scholar search failed: {exc}", "results": []}


@mcp.tool()
def search_pubmed(query: str, max_results: int = 5) -> dict[str, Any]:
    """Search PubMed via NCBI E-utilities for biomedical, biology, and chemistry literature."""
    limit = max(1, min(max_results, 20))
    base = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
    try:
        search_resp = _http_get(
            f"{base}/esearch.fcgi",
            params={"db": "pubmed", "term": query, "retmax": limit, "retmode": "json"},
        )
        pmids = search_resp.json().get("esearchresult", {}).get("idlist", [])
        if not pmids:
            return {"query": query, "count": 0, "results": []}

        summary_resp = _http_get(
            f"{base}/esummary.fcgi",
            params={"db": "pubmed", "id": ",".join(pmids), "retmode": "json"},
        )
        summary_data = summary_resp.json().get("result", {})
        results = []
        for pmid in pmids:
            rec = summary_data.get(pmid, {})
            pubdate = rec.get("pubdate", "")
            year_match = re.search(r"\b(19|20)\d{2}\b", pubdate)
            results.append(
                {
                    "pmid": pmid,
                    "title": _clean_text(rec.get("title", "")),
                    "journal": rec.get("fulljournalname") or rec.get("source", ""),
                    "year": int(year_match.group(0)) if year_match else pubdate,
                    "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
                }
            )
        return {"query": query, "count": len(results), "results": results}
    except Exception as exc:
        return {"query": query, "error": f"PubMed search failed: {exc}", "results": []}


@mcp.tool()
def lookup_pubchem(compound_name: str) -> dict[str, Any]:
    """Look up molecular properties for a chemical compound via PubChem PUG REST API."""
    encoded = urllib.parse.quote(compound_name.strip(), safe="")
    url = (
        f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{encoded}"
        "/property/MolecularFormula,MolecularWeight,IUPACName,CanonicalSMILES/JSON"
    )
    try:
        resp = _http_get(url)
        props = resp.json().get("PropertyTable", {}).get("Properties", [])
        if not props:
            return {"compound": compound_name, "error": "No compound found in PubChem."}
        item = props[0]
        cid = item.get("CID")
        smiles = (
            item.get("CanonicalSMILES")
            or item.get("ConnectivitySMILES")
            or item.get("SMILES")
            or ""
        )
        return {
            "compound": compound_name,
            "cid": cid,
            "molecular_formula": item.get("MolecularFormula", ""),
            "molecular_weight": item.get("MolecularWeight", ""),
            "iupac_name": item.get("IUPACName", ""),
            "smiles": smiles,
            "url": f"https://pubchem.ncbi.nlm.nih.gov/compound/{cid}" if cid else "",
        }
    except Exception as exc:
        return {"compound": compound_name, "error": f"PubChem lookup failed: {exc}"}


@mcp.tool()
def get_bibtex(doi: str) -> dict[str, Any]:
    """Fetch a verified BibTeX citation directly from a DOI via doi.org content negotiation."""
    clean_doi = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", doi.strip(), flags=re.I)
    if not clean_doi:
        return {"doi": doi, "error": "Empty DOI provided.", "bibtex": ""}
    doi_url = f"https://doi.org/{urllib.parse.quote(clean_doi, safe='/:;()[]')}"
    try:
        resp = _http_get(
            doi_url,
            extra_headers={"Accept": "application/x-bibtex; charset=utf-8"},
            retries=1,
        )
        bibtex = resp.text.strip()
        if not bibtex.startswith("@"):
            return {
                "doi": clean_doi,
                "url": doi_url,
                "error": "DOI resolver did not return valid BibTeX.",
                "bibtex": "",
            }
        return {"doi": clean_doi, "url": doi_url, "bibtex": bibtex}
    except Exception as exc:
        return {"doi": clean_doi, "url": doi_url, "error": f"BibTeX lookup failed: {exc}", "bibtex": ""}


@mcp.tool()
def web_search(query: str, max_results: int = 5) -> dict[str, Any]:
    """Run a free DuckDuckGo web search with retry/backoff for general, business, and patent queries."""
    limit = max(1, min(max_results, 20))
    last_exc: Exception | None = None
    for attempt in range(3):
        try:
            with DDGS() as ddgs:
                raw = list(ddgs.text(query, max_results=limit))
            results = [
                {
                    "title": _clean_text(item.get("title", "")),
                    "snippet": _clean_text(item.get("body", "")),
                    "url": item.get("href", ""),
                }
                for item in raw
            ]
            return {"query": query, "count": len(results), "results": results}
        except Exception as exc:
            last_exc = exc
            time.sleep(1.5 * (attempt + 1))
    return {"query": query, "error": f"Web search failed: {last_exc}", "results": []}


@mcp.tool()
def fetch_webpage(url: str, max_chars: int = 8000) -> dict[str, Any]:
    """Fetch an HTML page and extract clean readable text, truncated to max_chars."""
    limit = max(500, min(max_chars, 50000))
    try:
        resp = _http_get(url, timeout=25.0)
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "noscript"]):
            tag.decompose()
        title = _clean_text(soup.title.string) if soup.title and soup.title.string else ""
        text = _clean_text(soup.get_text(separator=" "))
        truncated = len(text) > limit
        return {
            "url": str(resp.url),
            "title": title,
            "truncated": truncated,
            "content": text[:limit],
        }
    except Exception as exc:
        return {"url": url, "error": f"Failed to fetch webpage: {exc}", "content": ""}


@mcp.tool()
def fetch_pdf_text(url: str, max_pages: int = 8, max_chars: int = 12000) -> dict[str, Any]:
    """Download a PDF in memory and extract text from the first max_pages, truncated to max_chars."""
    page_limit = max(1, min(max_pages, 30))
    char_limit = max(1000, min(max_chars, 50000))
    try:
        resp = _http_get(url, timeout=30.0)
        reader = PdfReader(io.BytesIO(resp.content))
        total_pages = len(reader.pages)
        pages_to_read = min(total_pages, page_limit)
        extracted = []
        for idx in range(pages_to_read):
            page_text = _clean_text(reader.pages[idx].extract_text() or "")
            if page_text:
                extracted.append(f"[Page {idx + 1}] {page_text}")
        full_text = "\n\n".join(extracted)
        return {
            "url": str(resp.url),
            "total_pages": total_pages,
            "pages_extracted": pages_to_read,
            "truncated": len(full_text) > char_limit,
            "content": full_text[:char_limit],
        }
    except Exception as exc:
        return {"url": url, "error": f"Failed to extract PDF text: {exc}", "content": ""}


if __name__ == "__main__":
    mcp.run(transport="stdio")
