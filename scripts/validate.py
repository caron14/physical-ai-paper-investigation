#!/usr/bin/env python3
"""papers/**/*.md の整合性検証: 必須項目 / arXiv ID 重複 / domain とパス一致 / URL 形式。"""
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
                errors.append(f"{path}: frontmatter に必須項目 {field} がありません")
        arxiv_id = p.get("arxiv_id", "")
        if arxiv_id and not ARXIV_ID_RE.match(arxiv_id):
            errors.append(f"{path}: arxiv_id の形式が不正です: {arxiv_id}")
        if arxiv_id in seen and arxiv_id:
            errors.append(f"{path}: arxiv_id {arxiv_id} が重複しています（既登録: {seen[arxiv_id]}）")
        if arxiv_id:
            seen[arxiv_id] = path
        domain = p.get("domain", "")
        if domain and domain not in DOMAINS:
            errors.append(f"{path}: 未定義の domain です: {domain}")
        if domain != p["_file_domain"]:
            errors.append(f"{path}: domain({domain}) と配置ディレクトリ({p['_file_domain']}) が一致しません")
        expected_url = f"https://arxiv.org/abs/{arxiv_id}"
        if p.get("url") and p["url"] != expected_url:
            errors.append(f"{path}: url が {expected_url} と一致しません: {p['url']}")

    if errors:
        print("検証エラー:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {len(papers)}件の論文ファイルを検証しました（重複なし・必須項目充足）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
