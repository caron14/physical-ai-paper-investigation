#!/usr/bin/env python3
"""Collect candidate papers mechanically via the arXiv API (for docs/execution.md Wave 1.5).

- Standard library only (urllib / xml.etree). Parses the arXiv API Atom feed.
- To respect rate limits, space requests 3 seconds apart by default (fetching is serial; selection and writing are parallel).
- Output is JSON. Papers whose arxiv_id is already in papers/index.yaml get existing=true.
- Search targets title, abstract, authors, and categories. Adoption decisions are made by the Scout/Researcher receiving these results.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = ROOT / "papers" / "index.yaml"
API_URL = "https://export.arxiv.org/api/query"

ATOM = {"atom": "http://www.w3.org/2005/Atom"}

# arXiv API queries corresponding to the Scout assignment table in docs/execution.md (domain x angle)
DOMAIN_QUERIES: dict[tuple[str, str], str] = {
    ('01-foundations', 'A'): '(all:"physical AI" OR all:"embodied AI") AND (all:survey OR all:review OR all:taxonomy)',
    ('02-perception-and-world-models', 'A'): '(all:"world model" AND all:robot) AND (all:"real robot" OR all:hardware OR all:deployment)',
    ('03-manipulation-and-grasping', 'A'): 'all:manipulation AND all:robot AND (all:"real robot" OR all:hardware)',
    ('04-locomotion-and-humanoids', 'A'): '(all:locomotion OR all:quadruped) AND all:robot AND (all:"real robot" OR all:hardware OR all:outdoor)',
    ('05-navigation-and-mobile-robots', 'A'): 'all:navigation AND (all:"mobile robot" OR all:robot) AND (all:"real robot" OR all:"field test")',
    ('06-aerial-underwater-field-robots', 'A'): '(all:drone OR all:UAV OR all:aerial) AND all:robot AND (all:"field test" OR all:"real-world" OR all:deployment)',
    ('07-vision-language-action', 'A'): '(all:"vision-language-action" OR all:"vision language action") AND all:robot AND (all:"real robot" OR all:hardware OR all:evaluation)',
    ('08-sim-to-real-and-robot-learning', 'A'): '(all:"sim-to-real" OR all:"sim to real") AND all:robot AND (all:"real robot" OR all:hardware)',
    ('09-safety-and-human-robot-interaction', 'A'): '(all:safety OR all:"collision avoidance") AND all:robot AND (all:"real robot" OR all:hardware)',
    ('10-multi-robot-systems', 'A'): '(all:"multi-robot" OR all:"swarm robotics") AND (all:"real robot" OR all:"field test" OR all:hardware)',
    ('01-foundations', 'B'): '(all:"robot foundation model" OR all:"embodied foundation model") AND (all:survey OR all:review OR all:framework)',
    ('02-perception-and-world-models', 'B'): '(all:"3D perception" OR all:"scene understanding") AND all:robot AND (all:"real-time" OR all:onboard OR all:"real robot")',
    ('03-manipulation-and-grasping', 'B'): '(all:grasping OR all:"pick and place" OR all:dexterous) AND all:robot AND (all:"real robot" OR all:experiment)',
    ('04-locomotion-and-humanoids', 'B'): '(all:humanoid OR all:bipedal) AND (all:"whole-body" OR all:locomotion OR all:manipulation) AND (all:"real robot" OR all:hardware)',
    ('05-navigation-and-mobile-robots', 'B'): '(all:SLAM OR all:"path planning") AND (all:"mobile robot" OR all:robot) AND (all:"real robot" OR all:deployment)',
    ('06-aerial-underwater-field-robots', 'B'): '(all:"underwater robot" OR all:"agricultural robot" OR all:"construction robot") AND (all:"field test" OR all:"real robot" OR all:deployment)',
    ('07-vision-language-action', 'B'): '(all:"robot foundation model" OR all:"generalist robot policy") AND (all:"real robot" OR all:hardware OR all:evaluation)',
    ('08-sim-to-real-and-robot-learning', 'B'): '(all:"robot learning" OR all:"imitation learning") AND all:robot AND (all:teleoperation OR all:"real robot" OR all:dataset)',
    ('09-safety-and-human-robot-interaction', 'B'): '(all:"human-robot interaction" OR all:HRI) AND (all:"real robot" OR all:"user study")',
    ('10-multi-robot-systems', 'B'): '(all:"multi-agent" AND all:robot) AND (all:deployment OR all:"real robot" OR all:experiment)',
}

ID_RE = re.compile(r"(\d{4}\.\d{4,5})(?:v(\d+))?$")


def existing_ids() -> set[str]:
    if not INDEX_PATH.exists():
        return set()
    return set(re.findall(r'arxiv_id:\s*"?(\d{4}\.\d{4,5})"?', INDEX_PATH.read_text(encoding="utf-8")))


def parse_feed(xml_text: bytes) -> list[dict]:
    root = ET.fromstring(xml_text)
    papers: list[dict] = []
    for entry in root.findall("atom:entry", ATOM):
        abs_url = entry.findtext("atom:id", default="", namespaces=ATOM).strip()
        m = ID_RE.search(abs_url.rstrip("/"))
        if not m:
            continue
        arxiv_id, version = m.group(1), (f"v{m.group(2)}" if m.group(2) else "v1")
        title = " ".join(entry.findtext("atom:title", default="", namespaces=ATOM).split())
        authors = [a.findtext("atom:name", default="", namespaces=ATOM).strip()
                   for a in entry.findall("atom:author", ATOM)]
        published = entry.findtext("atom:published", default="", namespaces=ATOM)
        summary = " ".join(entry.findtext("atom:summary", default="", namespaces=ATOM).split())
        categories = [c.get("term", "") for c in entry.findall("atom:category", ATOM)]
        pdf_url = ""
        for link in entry.findall("atom:link", ATOM):
            if link.get("rel") == "pdf":
                pdf_url = link.get("href", "")
        papers.append({
            "arxiv_id": arxiv_id,
            "arxiv_version": version,
            "title": title,
            "authors": authors,
            "year": int(published[:4]) if published[:4].isdigit() else None,
            "categories": categories,
            "summary": summary,
            "url": f"https://arxiv.org/abs/{arxiv_id}",
            "pdf_url": pdf_url or f"https://arxiv.org/pdf/{arxiv_id}",
        })
    return papers


def fetch(query: str, max_results: int) -> list[dict]:
    params = {
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance",
        "sortOrder": "descending",
    }
    url = f"{API_URL}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "physical-ai-paper-investigation/arxiv_search (scripts/arxiv_search.py)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return parse_feed(resp.read())


def fetch_with_retries(query: str, max_results: int, delay: float, retries: int = 3) -> list[dict]:
    """Retry on 429/503 and connection errors with exponential backoff (to respect API rate limits)."""
    for attempt in range(retries + 1):
        try:
            return fetch(query, max_results)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or attempt == retries:
                raise
        except urllib.error.URLError:
            if attempt == retries:
                raise
        time.sleep(max(delay, 1.0) * (2 ** attempt))
    raise RuntimeError("unreachable")  # pragma: no cover


def main() -> int:
    ap = argparse.ArgumentParser(description="Collect Physical AI / robotics paper candidates via the arXiv API")
    ap.add_argument("--query", action="append", default=[], help="arXiv API search query (repeatable)")
    ap.add_argument("--domain", help="domain dir in docs/execution.md (used together with --angle)")
    ap.add_argument("--angle", choices=["A", "B"], help="A=direct terms / B=method terms")
    ap.add_argument("--all-presets", action="store_true", help="run all 20 domain x angle queries")
    ap.add_argument("--max-results", type=int, default=20, help="maximum number of results per query (default 20)")
    ap.add_argument("--delay", type=float, default=3.0, help="request interval (seconds, default 3.0)")
    ap.add_argument("--out", default="working/arxiv-search/results.json", help="output JSON path")

    args = ap.parse_args()
    queries: list[tuple[str, str]] = [(q, q) for q in args.query]
    if args.all_presets:
        queries += [(f"{d}:{a}", q) for (d, a), q in DOMAIN_QUERIES.items()]
    elif args.domain and args.angle:
        key = (args.domain, args.angle)
        if key not in DOMAIN_QUERIES:
            ap.error(f"Unknown assignment: {key} (views: {sorted(DOMAIN_QUERIES)})")
        queries.append((f"{key[0]}:{key[1]}", DOMAIN_QUERIES[key]))
    if not queries:
        ap.error("specify one of --query / --domain+--angle / --all-presets")

    known = existing_ids()
    seen: dict[str, dict] = {}
    errors: list[str] = []
    for i, (label, query) in enumerate(queries):
        if i > 0:
            time.sleep(args.delay)
        try:
            results = fetch_with_retries(query, args.max_results, args.delay)
        except Exception as e:  # noqa: BLE001 - record the per-query failure and continue
            errors.append(f"{label}: {e}")
            continue
        for paper in results:
            paper["existing"] = paper["arxiv_id"] in known
            paper["query"] = label
            seen.setdefault(paper["arxiv_id"], paper)

    papers = sorted(seen.values(), key=lambda p: (-(p["year"] or 0), p["arxiv_id"]))
    out_path = ROOT / args.out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "queries": [{"label": label, "query": q} for label, q in queries],
        "errors": errors,
        "count": len(papers),
        "new_count": sum(1 for p in papers if not p["existing"]),
        "existing_count": sum(1 for p in papers if p["existing"]),
        "papers": papers,
    }
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(papers)} papers to {out_path} (new {payload['new_count']} / existing {payload['existing_count']} / errors {len(errors)})")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
