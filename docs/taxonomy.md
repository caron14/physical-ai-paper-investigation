# 領域定義 (taxonomy)

各論文は primary domain を1つだけ持ち、配置先は `papers/<domain>/` とする。
primary domain は「論文の主貢献が、どの課題・領域を対象とするか」で決める。
横断的なテーマ（survey, case-study 等）はディレクトリではなく `tags` で表す。

## primary domain の決定規則

1. ロボットの能力・作業課題が主対象なら `02`〜`06` および `10` の該当領域を選ぶ。
2. 汎用モデル・基盤能力（VLA、world model 等）そのものが主貢献なら `07`、知覚・状態推定が中心なら `02` とする。特定作業の実機成功が中心であれば、その作業の領域（`03`〜`06` 等）を優先し、手法は `tags` で表す。
3. sim-to-real 転移や実機学習の基盤（テレオペレーション、模倣学習データ等）が中心なら `08`。
4. 物理安全・人間との協調が中心なら `09`。ただし特定作業の安全性検証は、その作業の領域を優先し、安全面は `tags` で表す。
5. ドメインをまたぐ総論・分類・ロードマップの整理が主貢献なら `01-foundations`。
6. 特定産業の業務プロセスへの組み込み・導入実証が主貢献なら、領域によらず姉妹リポジトリ `../agentic-ai-industry-paper-investigation` を優先する（本リポジトリではロボット能力・検証自体が中心のもののみ扱う）。

| dir | 領域 | 対象とする課題 | 対象外の境界例 |
|---|---|---|---|
| `01-foundations` | Foundations and Surveys | ドメインをまたぐサーベイ、能力・課題の分類体系、ロードマップ、実機検証事例の整理 | 特定能力・課題の手法提案（該当領域へ）、産業導入フレームワークが主貢献のもの |
| `02-perception-and-world-models` | Perception and World Models | ロボット向け知覚、3Dシーン理解、物理世界モデル、状態推定・自己位置推定 | ロボットと結びつかない汎用視覚モデル、シミュレーションのみの知覚ベンチマーク |
| `03-manipulation-and-grasping` | Manipulation and Grasping | 把持、ピック＆プレース、器用な操作、両腕操作などの実機マニピュレーション | シミュレーションのみの操作学習、汎用ポリシー学習そのものが主貢献のもの（`07`） |
| `04-locomotion-and-humanoids` | Locomotion and Humanoids | 歩行・走行、二足／四足ロボット、ヒューマノイドの全身制御と実機移動 | シミュレーションのみの歩行学習（実機転移検証を伴うものは `08`） |
| `05-navigation-and-mobile-robots` | Navigation and Mobile Robots | 屋内・屋外の移動自律、SLAM、経路計画、移動マニピュレーション | 道路交通の自動運転そのもの、シミュレーションのみの経路計画ベンチマーク |
| `06-aerial-underwater-field-robots` | Aerial, Underwater, and Field Robots | ドローン・水中ロボット、農業・建設・災害現場等の屋外フィールドロボット | 農業・建設等の業務プロセス／導入成果が主貢献のもの（姉妹repo agentic `06`）、シミュレーションのみの飛行制御 |
| `07-vision-language-action` | Vision-Language-Action Models | 汎用ロボットポリシー、VLAモデル、実機での汎化・言語指示追従の評価 | シミュレーションのみの汎化評価、ロボットと結びつかないマルチモーダル基盤モデル |
| `08-sim-to-real-and-robot-learning` | Sim-to-Real and Robot Learning | sim-to-real転移、ドメインランダム化、模倣学習・実機学習のデータ基盤、テレオペレーション | 実機転移検証のないシミュレーション内学習のみ、汎用MLの実験管理・運用（姉妹repo mlops） |
| `09-safety-and-human-robot-interaction` | Safety and Human-Robot Interaction | 物理安全、衝突回避、人間との協調・インタラクション、受容性・信頼性の実機／フィールド評価 | 特定作業の安全性検証（その作業の領域を優先）、情報エージェントの安全・準拠（姉妹repo） |
| `10-multi-robot-systems` | Multi-Robot Systems | 複数ロボットの協調制御・分散意思決定、群ロボットの実機実験・展開 | 情報空間内のマルチエージェント（LLM等）、シミュレーションのみの群制御ベンチマーク |

## タグ一覧（横断テーマ）

`survey`, `case-study`, `field-study`, `real-robot-evaluation`, `sim-to-real`, `imitation-learning`, `reinforcement-learning`, `vision-language-action`, `world-model`, `teleoperation`, `manipulation`, `grasping`, `locomotion`, `humanoid`, `navigation`, `multi-robot`, `human-robot-interaction`, `safety`, `digital-twin`, `foundation-model`

## `robot_type`（frontmatter）の分類

`docs/taxonomy.md` の分類から1つ（複数種別にまたがる場合は `cross-cutting`）。

論文の主対象ロボット種別を1つ入れる。複数種別にまたがる研究は `cross-cutting`、いずれでもない場合は `other` とする。

`manipulator`, `humanoid`, `legged-robot`, `mobile-robot`, `aerial-robot`, `underwater-robot`,
`vehicle`, `multi-robot`, `cross-cutting`, `other`


## `evidence_setting`（frontmatter）の分類

`docs/taxonomy.md` の分類から1つ（abs／本文で確認できた範囲のみ。未確認は推測しない）。

検証環境を1つ入れる。複数環境にまたがる研究は `cross-cutting`、サーベイ・分析論文は `survey-or-analysis` とする。

`real-robot-lab`, `field-deployment`, `validated-transfer`, `survey-or-analysis`, `cross-cutting`


## 領域の新設・変更

- 新領域は「同種の論文が複数あり、タグでは表現できない」場合のみ本ファイルに定義して新設する。
- 一度論文を配置した領域名は変更しない（変更する場合は全ファイルの移設と frontmatter 更新を同時に行う）。
