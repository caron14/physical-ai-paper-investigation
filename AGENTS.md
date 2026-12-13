# AGENTS.md — 本リポジトリで作業する LLM への指示

本ファイルが本リポジトリにおける指示の正である（`CLAUDE.md` はこれを参照するだけ）。
作業前に必ず `docs/taxonomy.md` と `docs/inclusion-criteria.md`、`templates/paper.md` を読むこと。

## 1. 対象条件（必須）

- 対象は **arXiv 論文のみ**。arXiv 以外の論文・記事は登録しない。
- **Physical AI が主テーマ**の論文のみ。物理環境で動作するロボット／具身システム（実機ロボット、ドローン、モバイルロボット等）を対象とし、実機評価・実世界展開・実証された sim-to-real 転移のいずれかによる検証を伴う研究のみ。シミュレーションのみのベンチマーク／性能評価は、実機検証への接続が確認できない限り対象外。
- PDF 本体は保存しない。`https://arxiv.org/abs/<arxiv_id>` へのリンクのみを記録する。

## 2. 真実性（必須・捏造禁止）

- `arxiv_id` / タイトル / 著者 / 年は、arXiv の abs ページを実際に取得して確認してから書く。確認できない値は書かない。
- 論文の主張・評価結果・数値は、abs ページ（必要なら本文）で確認できた範囲のみ記述する。未確認事項は「未確認」と明記し、推測で埋めない。
  特に「実機で検証済み」と要約にない限り断定しない。シミュレーション結果を実機結果のように書かない。
- 同じ `arxiv_id` の論文を二重に登録しない。追加前に `papers/index.yaml` と `papers/` 配下を検索して重複を確認する。

## 3. ファイル規約

- 配置先：`papers/<domain>/<arxiv-id-without-version>-<english-slug>.md`
- frontmatter（YAML）に必須項目：`arxiv_id`, `arxiv_version`, `title`, `authors`, `year`,
  `domain`, `robot_type`, `evidence_setting`, `tags`, `status`, `url`
  - `robot_type` は `docs/taxonomy.md` の分類から1つ（複数種別にまたがる場合は `cross-cutting`）。
  - `evidence_setting` は `docs/taxonomy.md` の分類から1つ（abs／本文で確認できた範囲のみ。未確認は推測しない）。
- 本文は `templates/paper.md` の固定見出しをそのまま使う（見出し名を変更しない）。
- `domain` は `docs/taxonomy.md` に定義された10領域のいずれか1つ。横断テーマは `tags` に入れる。

## 4. Subagent を使った並列調査

- 調査は `docs/execution.md` の Wave 構成に従う：Scout（候補探索）→ Researcher（執筆）→ Verifier（検証）→ Integrator（集約）。
- **README.md の論文リストと `papers/index.yaml` を編集できるのは統合担当（メインセッション）のみ。** Subagent は割り当てられた論文ファイルのみを書く（権限マトリクスは `docs/execution.md`）。
- 集約は手編集せず `scripts/build_index.py` で生成し、`scripts/validate.py` で検証する。

## 5. 実行コマンド（OpenCode）

- `/physical-investigate <1領域あたり目標件数>` — 並列調査全体の起動（`.opencode/commands/physical-investigate.md`）
- `/physical-aggregate` — index.yaml / README 論文リストの再生成と検証（`.opencode/commands/physical-aggregate.md`）

## 6. 姉妹リポジトリとの境界

- 姉妹リポジトリとの境界は次のとおり。
- 汎用MLの運用・ライフサイクル管理（MLOps／LLMOps）や、特定産業の業務プロセスへの組み込み実証（Agentic AIの産業利用）が主テーマの論文は、それぞれ `../mlops-paper-investigation`、`../agentic-ai-industry-paper-investigation` 側で扱う。
- 本リポジトリに登録するのは、ロボット／具身システムの能力自体、または実機での検証・展開そのものが主貢献の研究に限る。製造・農業・建設等の現場は対象となり得るが、中心が業務成果・導入知見の場合は姉妹repo側（agentic）を優先する。

