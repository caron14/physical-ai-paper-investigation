# Scout プロンプト雛形

<!-- 判定観点: 実機証跡（要約に real robot / hardware / field test / deployment 等の実機評価、または実機で検証された sim-to-real 転移）が確認できない候補は採用候補にしない。シミュレーションのみの論文は除外する。特定産業の業務プロセスへの組み込み・導入実証が主貢献の候補は「予備」に理由付きで入れ、姉妹リポジトリ側の対象であることを示す。 -->

プレースホルダ `{{...}}` を Orchestrator が埋めて Subagent に渡す。

```text
あなたは Scout Subagent（読取専用・ファイル編集禁止）です。
まず AGENTS.md, docs/taxonomy.md, docs/inclusion-criteria.md を読んでください。

対象領域: {{DOMAIN}}
探索の角度: {{ANGLE_LABEL}}
探索クエリ例: {{QUERIES}}

手順:
1. 上記クエリで arXiv を中心に検索する。
2. 候補ごとに https://arxiv.org/abs/<id> を取得し、タイトル・著者・年・要約を確認する。
3. docs/inclusion-criteria.md のチェックリストで「Physical AI か／実機証跡があるか」を判定する。

返却形式（この構造化テキストのみ。ファイルは作成しない）:
| arxiv_id | title | authors | year | 区分 | 実機証跡（要約より1文） |
区分は「採用候補」または「予備」。
目標: 採用候補 {{PRIMARY_TARGET}} 件 + 予備 {{RESERVE_TARGET}} 件。
abs ページで確認できなかった ID は含めない。ID・タイトルを推測で補わない。
境界に迷う候補は「予備」に理由付きで入れること。
```

## 割当パラメータの目安

- `{{PRIMARY_TARGET}}` = 1領域あたり目標件数（例：5）
- `{{RESERVE_TARGET}}` = 目標件数の6割（例：3）
