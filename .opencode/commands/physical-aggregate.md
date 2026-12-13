---
description: 論文ファイルから papers/index.yaml と README 論文リストを再生成し、検証して報告する
---

あなたは集約担当（Orchestrator）です。次を実行してください。

1. `python3 scripts/build_index.py` を実行し、papers/index.yaml と README.md の論文リスト（<!-- PAPER-LIST --> マーカー間）を再生成する。手編集はしない。
2. `python3 scripts/validate.py` を実行し、検証エラーを修正する。
3. 領域別件数と合計、検証結果を報告する。
