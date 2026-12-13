---
description: Subagent を最大並列で起動し、Physical AI 論文（arXiv のみ）を調査・登録する
---

docs/execution.md の Wave 構成に厳密に従い、Physical AI 論文の並列調査を実行してください。
$1 は「1領域あたりの目標件数」（空欄なら 5）。助手はメインセッションの Orchestrator として振る舞い、このコマンドを子セッションに委譲しないでください。

手順:
1. docs/execution.md の Scout 割当表に従い、10領域 × 2角度 = 20 Scout（physical-scout 相当の general subagent）を同時に起動する。各 Scout には docs/prompts/scout.md の雛形へ割当パラメータを埋めた自己完結プロンプトと、目標（採用候補 $1 件 + 予備 3 件以上）を渡す。
2. 全 Scout の返却を待ち、working/runs/<run-id>/candidates.yaml に集約して重複排除・採用判定を行う（台帳の作成は Orchestrator のみ）。
3. 採用候補を1エージェント3件にバッチ化し、Researcher subagent 群を並列起動する。割当IDと出力パスは台帳で固定し、各 Researcher は docs/prompts/researcher.md に従って割り当て分だけを執筆する。却下時は予備候補で補充する。
4. 執筆完了分を領域ごとに Verifier subagent へ並列で検証させる（docs/prompts/verifier.md）。差戻し分は最大2周まで再割当する。
5. 最後に /physical-aggregate 相当の集約（scripts/build_index.py + scripts/validate.py）を実行し、結果（領域別件数・却下・差戻し件数）を報告する。
