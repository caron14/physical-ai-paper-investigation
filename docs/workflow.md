# 論文追加ワークフロー（単独実行時の手順）

並列実行時は `docs/execution.md` が正。本ファイルは1件だけ追加する場合の手順である。

1. `docs/inclusion-criteria.md` の必須条件・チェックリストを確認する。
2. arXiv abs ページを取得し、`arxiv_id` / タイトル / 著者 / 年 / バージョンを確認する。
3. `papers/index.yaml` と `papers/` 配下で `arxiv_id` の重複を確認する。
4. `docs/taxonomy.md` の決定規則に従い primary domain を1つ決める（追加必須項目 `robot_type`、`evidence_setting` は分類から1つ決める）。
5. `templates/paper.md` をコピーして `papers/<domain>/<arxiv-id>-<slug>.md` を作成し、frontmatter と本文を埋める。
   検証環境（実機実験室／フィールド／sim-to-real 転移）は確認できた場合のみ書く。
6. `python3 scripts/build_index.py` で `papers/index.yaml` と README 論文リストを再生成する。
7. `python3 scripts/validate.py` で重複・必須項目・リンク整合を検証する。
