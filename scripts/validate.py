#!/usr/bin/env python3
"""Validate consistency of papers/**/*.md: required fields / duplicate arXiv IDs / domain-path agreement / URL format."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_index import DOMAINS, REQUIRED_FIELDS, collect  # noqa: E402

ARXIV_ID_RE = re.compile(r"^\d{4}\.\d{4,5}$")


def main() -> int:
    papers = collect()
    errors: list[str] = []
    seen: dict[str, str] = {}

    for p in papers:
        path = p["_path"]
        for field in REQUIRED_FIELDS:
            if not p.get(field):
                errors.append(f"{path}: required frontmatter field {field} is missing")
        arxiv_id = p.get("arxiv_id", "")
        if arxiv_id and not ARXIV_ID_RE.match(arxiv_id):
            errors.append(f"{path}: arxiv_id format is invalid: {arxiv_id}")
        if arxiv_id in seen and arxiv_id:
            errors.append(f"{path}: duplicate arxiv_id {arxiv_id} (already registered: {seen[arxiv_id]})")
        if arxiv_id:
            seen[arxiv_id] = path
        domain = p.get("domain", "")
        if domain and domain not in DOMAINS:
            errors.append(f"{path}: undefined domain: {domain}")
        if domain != p["_file_domain"]:
            errors.append(f"{path}: domain ({domain}) does not match placement directory ({p['_file_domain']})")
        expected_url = f"https://arxiv.org/abs/{arxiv_id}"
        if p.get("url") and p["url"] != expected_url:
            errors.append(f"{path}: url does not match {expected_url}: {p['url']}")

    if errors:
        print("Validation errors:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: validated {len(papers)} paper files (no duplicates, required fields satisfied)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
