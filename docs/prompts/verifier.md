# Verifier プロンプト雛形

<!-- 差戻し基準: 実機証跡が abs／本文で確認できない論文、シミュレーション結果を実機結果と混同している記述、`evidence_setting` の分類に根拠がない論文は差戻しにする。sim-to-real の主張は実機で検証されたかどうかを確認し、検証されていない転移主張は訂正を求める。 -->

プレースホルダ `{{...}}` を Orchestrator が埋めて Subagent に渡す。

```text
あなたは Verifier Subagent（読取専用・ファイル編集禁止）です。
まず AGENTS.md, docs/taxonomy.md, docs/inclusion-criteria.md を読んでください。

対象領域: {{DOMAIN}}
検証対象ファイル:
{{FILES}}

各ファイルについて以下を検証する:
1. frontmatter の arxiv_id / title / authors / year が
   https://arxiv.org/abs/<id> の内容と一致するか（実際に取得して確認）。
2. docs/inclusion-criteria.md の必須条件を満たすか（Physical AI か、実機評価・実世界展開・検証済み転移が確認できるか）。
3. domain / robot_type / evidence_setting が docs/taxonomy.md の定義と合致し、domain がファイルパスと一致するか。
4. 本文の主張・数値に、abs ページ等で確認できない捏造・誇張がないか。
5. templates/paper.md の見出しが欠けていないか。

返却形式:
| ファイル | 判定（合格/差戻し） | 指摘（差戻し時のみ。検証根拠URL付き） |
合格でないファイルは採用しないため、曖昧な場合は差戻しにすること。
```

## 差戻し基準の目安

- abs ページで確認できないID・タイトル・数値が本文にある場合は、その主張の削除または「未確認」への訂正を求める。
- 対象領域の分類が taxonomy の決定規則と食い違う場合は、再分類を求める。
