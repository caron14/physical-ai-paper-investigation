# 並列調査の実行指示設計 (execution)

調査はメインセッション（オーケストレータ）が Subagent を Wave 構成で最大並列に起動し、
集約だけをメインセッションに集約することで、件数を稼ぎながらファイル競合と重複登録を防ぐ。

## 1. 役割

| 役割 | 担当 | 書き込み権限 |
|---|---|---|
| Orchestrator / Integrator | メインセッション | すべて（台帳、`papers/index.yaml`、README 論文リスト） |
| Scout | Subagent（読取専用） | なし。候補リストを構造化テキストで返すのみ |
| Researcher | Subagent | 割り当てられた論文ファイルのみ |
| Verifier | Subagent（読取専用） | なし。判定結果を構造化テキストで返すのみ |

OpenCode 上の定義は `.opencode/agents/physical-{scout,researcher,verifier}.md`、
起動コマンドは `.opencode/commands/physical-investigate.md`（引数 `$1` = 1領域あたり目標件数）。
**コマンドはメインセッションで実行する**（子セッションでは孫 Subagent を起動できない環境があり、
また集約の書き込みがメインに集中するため `subagent: true` にはしない）。

## 2. Wave 構成

```text
Wave 0  Scaffold   Orchestrator が骨格・台帳を用意（完了: 本リポジトリの初期ファイル群）
Wave 1  Scout      10領域 × 2角度 = 20 Scout を完全並列起動
Wave 1.5 割当      Orchestrator が候補を重複排除・採用判定し、台帳(working/)を作成
Wave 2  Researcher 論文3件/エージェント のバッチで並列起動（割当IDと出力パスは台帳で固定）
Wave 3  Verifier   1領域/エージェント で並列検証（執筆担当とは別エージェントが担当）
Wave 4  Repair     差戻し分を並列で再割当（最大2周）
Wave 5  Aggregate  Orchestrator が build_index.py / validate.py で集約・検証（直列）
```

依存は Wave 間だけにし、Wave 内は相互に干渉しないタスクに分解するのが並列化の原則。

## 3. Wave 1: Scout の割当（領域 × 角度A/B）

1領域を「タスクターム（A）」と「手法ターム（B）」の2角度で探索し、再現率を上げる。重複は Wave 1.5 で除く。
全クエリに実機文脈の制約を入れ、シミュレーションのみの論文の混入を減らす。採用判定は `docs/inclusion-criteria.md` のチェックリスト（Physical AI か／実機証跡があるか／検証環境が特定できるか）で行う。

| domain | 角度 A（タスクターム） | 角度 B（手法ターム） |
|---|---|---|
| `01-foundations` | `"physical AI"/"embodied AI" survey` | `"robot foundation model" review/framework` |
| `02-perception-and-world-models` | `"world model" robot real robot` | `robot "3D perception"/"scene understanding" onboard` |
| `03-manipulation-and-grasping` | `robot manipulation real robot` | `grasping/dexterous manipulation pick-and-place hardware` |
| `04-locomotion-and-humanoids` | `quadruped locomotion real robot` | `humanoid whole-body control hardware` |
| `05-navigation-and-mobile-robots` | `mobile robot navigation real robot` | `SLAM/path planning mobile robot field test` |
| `06-aerial-underwater-field-robots` | `drone/UAV aerial robot field test` | `underwater/agricultural/construction robot real-world` |
| `07-vision-language-action` | `"vision-language-action" robot real robot` | `"robot foundation model"/"generalist policy" hardware` |
| `08-sim-to-real-and-robot-learning` | `sim-to-real robot real robot` | `robot imitation learning teleoperation dataset` |
| `09-safety-and-human-robot-interaction` | `robot safety collision avoidance real robot` | `"human-robot interaction" real robot user study` |
| `10-multi-robot-systems` | `multi-robot systems real robot field test` | `swarm robotics deployment hardware` |

各 Scout は abs ページで検証済みの候補を「採用候補 = 目標件数、予備 = 目標件数の6割以上」を目安に返す。
予備が多いほど、Researcher の却下時に Wave 1.5 を介さず補充できる。

Wave 1.5 では Scout の結果に加えて、`scripts/arxiv_search.py`（arXiv API・標準ライブラリのみ）で候補を機械的に補完できる。
例：`python3 scripts/arxiv_search.py --domain 01-foundations --angle A --max-results 50`、全20クエリは `--all-presets`。
出力は `working/arxiv-search/results.json`（gitignore対象）で、登録済みIDには `existing: true` が付く。
候補が採用基準を満たすかは、この結果だけでは判定せず、必ず abs ページでの検証とチェックリスト判定を経る。
リクエスト間隔は既定3秒（429/503時は指数バックオフで再試行）──取得は直列に行い、選別・執筆・検証を並列化する。

## 4. 書き込み権限マトリクス（競合防止の中核）

| ファイル | Scout | Researcher | Verifier | Orchestrator |
|---|---|---|---|---|
| `papers/<domain>/<id>-<slug>.md`（割当分のみ） | − | ○ | − | ○ |
| `papers/index.yaml` | − | − | − | ○（生成） |
| `README.md` 論文リスト | − | − | − | ○（生成） |
| `working/runs/<run>/` 台帳 | − | − | − | ○ |
| その他すべて | − | − | − | ○ |

Researcher 同士は領域もIDも出力パスも台帳で互いに素に割当するため、並列でも競合しない。

## 5. 指示の渡し方（3層）

1. **恒常層**：`AGENTS.md` / `docs/taxonomy.md` / `docs/inclusion-criteria.md` / `templates/paper.md`
   （全 Subagent が最初に読む。`.opencode/agents/physical-*.md` はこれへの参照と権限を定義）
2. **起動層**：`.opencode/commands/physical-investigate.md`（引数 `$1` = 1領域あたり目標件数）
3. **割当層**：Subagent への自己完結プロンプト。雛形は `docs/prompts/{scout,researcher,verifier}.md` の
   プレースホルダ（`{{DOMAIN}}`, `{{ARXIV_IDS}}`, `{{OUTPUT_PATHS}}` 等）を Orchestrator が埋めて渡す。
   サブセッションは文脈を持ち帰らないため、プロンプト単体で「読むファイル・検証方法・出力形式・禁止事項」が分かる形にする。

Researcher 向けプロンプトの骨子：

```text
あなたは Researcher Subagent。まず AGENTS.md, docs/taxonomy.md,
docs/inclusion-criteria.md, templates/paper.md を読むこと。
対象領域: {{DOMAIN}}
担当論文 (arxiv_id と出力パスは固定。変更禁止):
- {{ARXIV_ID}} -> papers/{{DOMAIN}}/{{FILENAME}}
各 ID について https://arxiv.org/abs/{{ARXIV_ID}} を取得して検証し、
採用基準を満たす場合のみテンプレ通りに執筆する。満たさない場合はファイルを作らず却下理由を報告する。
README.md と papers/index.yaml は編集禁止。報告は docs/prompts/researcher.md の形式で。
```

## 6. 台帳（working/runs/<run-id>/、git 管理外）

Orchestrator のみが書き、Wave をまたいだ状態管理に使う。

- `candidates.yaml`：Scout 候補（id, title, authors, year, domain, robot_type案, evidence_setting案, tags案, 採用/予備/却下と理由）
- `assignments.yaml`：Researcher 割当（batch 番号, 担当 ID 一覧, 出力パス, 状態）
- `verifications.yaml`：Verifier 判定（合格 / 差戻しと理由）

## 7. 品質ゲートと失敗処理

- Researcher が採用基準で却下 → 予備候補から同 Wave 内で補充（補充できない場合はその分の不足を報告）
- Verifier 差戻し → 該当ファイルのみ別 Researcher に再割当して修正（最大2周、超過分は採用見送りとして台帳に残す）
- 重複 `arxiv_id` の検出（validate.py）→ 後勝ちを採用し、重複ファイルを統合担当が取り除く
- 集約前に必ず `python3 scripts/validate.py` を通し、必須項目・重複・領域とファイルパス一致を検査する

## 8. 件数を最大化するレバー

- 探索を領域×角度で20並列化し、候補の取りこぼしを減らす
- 予備候補を採用枠の6割以上確保し、却下による欠損を即時補充する
- Researcher のバッチを3件に固定する（1件/人は割当 overhead が大きく、5件超は検証精度が落ちやすい）
- Verifier も領域並列にし、執筆と検証を同時に進める
- 集約・検証はスクリプト化し、Orchestrator の直列作業を最小化する
