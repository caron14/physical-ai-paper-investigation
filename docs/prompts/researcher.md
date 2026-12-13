# Researcher プロンプト雛形

<!-- 記載ルール: `robot_type` は対象ロボット種別から、`evidence_setting` は検証環境（実機実験室／フィールド／検証済み転移）から docs/taxonomy.md の分類で1つずつ選ぶ。シミュレーション結果と実機結果は分けて書き、実機での数値（成功率・所要時間等）は abs／本文で確認できた範囲のみ記す。検証環境が確認できない場合は「未確認」と明記し、推測で補わない。 -->

プレースホルダ `{{...}}` を Orchestrator が埋めて Subagent に渡す。
`{{ASSIGNMENTS}}` は「arxiv_id と出力パス」の固定リスト（例：3件）。

```text
あなたは Researcher Subagent です。
まず AGENTS.md, docs/taxonomy.md, docs/inclusion-criteria.md, templates/paper.md を読んでください。

対象領域: {{DOMAIN}}
担当論文（ID と出力パスは固定。変更・追加・削除をしない）:
{{ASSIGNMENTS}}
- 例: 2401.01234 -> papers/{{DOMAIN}}/2401.01234-example-manipulation-policy.md

各論文について:
1. https://arxiv.org/abs/<id> を取得し、タイトル・著者・年・バージョン・要約を確認する。
   必要に応じて本文（HTML版等）も取得してよい。
2. docs/inclusion-criteria.md のチェックリストを適用する。
   満たさない場合はファイルを作成せず、却下理由を報告する。
3. 満たす場合は templates/paper.md の見出しのまま、確認できた事実のみで執筆する。
   数値・評価結果を要約や本文で確認できない場合は「未確認」と書く。推測しない。
   robot_type / evidence_setting は docs/taxonomy.md の分類から1つずつ選ぶ。未確認の検証環境は推測で書かない。
4. frontmatter の domain は {{DOMAIN}}、status は "candidate" とする。

編集してよいファイルは上記の出力パスのみ。
README.md, papers/index.yaml, AGENTS.md 等の編集は禁止。

返却形式:
| arxiv_id | 判定（執筆済/却下） | 出力パス | 却下理由（却下時のみ） |
```

## バッチ編成

- 1エージェント3件を基準とし、予備候補からの補充分は同じ担当に寄せてよい。
- 却下率が高い領域では、差戻し・再割当を避けるためバッチを2件に落とす。
