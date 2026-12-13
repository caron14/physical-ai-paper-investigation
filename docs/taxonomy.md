# Domain definitions (taxonomy)

Each paper has exactly one primary domain, and its placement is `papers/<domain>/`.
The primary domain is decided by "which problem/domain the paper's main contribution targets."
Cross-cutting themes (survey, case-study, etc.) are represented by `tags`, not by directories.

## Rules for deciding the primary domain

1. If a robot capability or work task is the main subject, choose the corresponding domain among `02` to `06` and `10`.
2. If a general-purpose model or foundation capability itself (VLA, world model, etc.) is the main contribution, use `07`; if perception or state estimation is central, use `02`. If success on a real robot for a specific task is central, prioritize the domain of that task (`03` to `06`, etc.) and represent the method in `tags`.
3. If sim-to-real transfer or foundations for real-robot learning (teleoperation, imitation-learning data, etc.) are central, use `08`.
4. If physical safety or collaboration with humans is central, use `09`. However, for safety verification of a specific task, prioritize that task's domain and represent the safety aspect in `tags`.
5. If the main contribution is a cross-domain survey, classification, or roadmap organization, use `01-foundations`.
6. If embedding into, or a deployment demonstration for, a specific industry's business processes is the main contribution, exclude it regardless of domain (this repository handles only work whose focus is robot capability or verification itself).

| dir | Domain | Problems targeted | Boundary examples excluded |
|---|---|---|---|
| `01-foundations` | Foundations and Surveys | Cross-domain surveys, taxonomies of capabilities and tasks, roadmaps, organization of real-robot verification cases | Method proposals for a specific capability/task (to the relevant domain); work whose main contribution is an industry adoption framework |
| `02-perception-and-world-models` | Perception and World Models | Robot perception, 3D scene understanding, physical world models, state estimation and self-localization | General-purpose vision models not tied to robots, simulation-only perception benchmarks |
| `03-manipulation-and-grasping` | Manipulation and Grasping | Real-robot manipulation such as grasping, pick-and-place, dexterous manipulation, and bimanual operation | Simulation-only manipulation learning; work whose main contribution is general-purpose policy learning itself (`07`) |
| `04-locomotion-and-humanoids` | Locomotion and Humanoids | Walking/running, bipedal/quadruped robots, whole-body control of humanoids and real-robot locomotion | Simulation-only locomotion learning (work with real-robot transfer verification belongs in `08`) |
| `05-navigation-and-mobile-robots` | Navigation and Mobile Robots | Indoor/outdoor locomotion autonomy, SLAM, path planning, mobile manipulation | Road-traffic autonomous driving itself, simulation-only path-planning benchmarks |
| `06-aerial-underwater-field-robots` | Aerial, Underwater, and Field Robots | Drones/underwater robots, outdoor field robots in agriculture, construction, disaster sites, etc. | Work whose main contribution is business processes/deployment outcomes in agriculture, construction, etc., simulation-only flight control |
| `07-vision-language-action` | Vision-Language-Action Models | General-purpose robot policies, VLA models, evaluation of generalization and language-instruction following on real robots | Simulation-only generalization evaluation, multimodal foundation models not tied to robots |
| `08-sim-to-real-and-robot-learning` | Sim-to-Real and Robot Learning | sim-to-real transfer, domain randomization, data foundations for imitation learning and real-robot learning, teleoperation | Learning solely within simulation without real-robot transfer verification, general ML experiment management/operations |
| `09-safety-and-human-robot-interaction` | Safety and Human-Robot Interaction | Physical safety, collision avoidance, collaboration/interaction with humans, real-robot/field evaluation of acceptance and trust | Safety verification for a specific task (prioritize that task's domain), safety/compliance of information agents |
| `10-multi-robot-systems` | Multi-Robot Systems | Coordinated control and distributed decision-making of multiple robots, real-robot experiments/deployment of swarm robots | Multi-agent systems in information space (LLMs, etc.), simulation-only swarm-control benchmarks |

## Tag list (cross-cutting themes)

`survey`, `case-study`, `field-study`, `real-robot-evaluation`, `sim-to-real`, `imitation-learning`, `reinforcement-learning`, `vision-language-action`, `world-model`, `teleoperation`, `manipulation`, `grasping`, `locomotion`, `humanoid`, `navigation`, `multi-robot`, `human-robot-interaction`, `safety`, `digital-twin`, `foundation-model`

## Classification for `robot_type` (frontmatter)

Choose one from the classification in `docs/taxonomy.md` (if spanning multiple types, use `cross-cutting`).

Enter one value for the paper's main target robot type. For research spanning multiple types, use `cross-cutting`; if none applies, use `other`.

`manipulator`, `humanoid`, `legged-robot`, `mobile-robot`, `aerial-robot`, `underwater-robot`,
`vehicle`, `multi-robot`, `cross-cutting`, `other`


## Classification for `evidence_setting` (frontmatter)

Choose one from the classification in `docs/taxonomy.md` (only within the range confirmed in the abs page/full text; do not guess anything unconfirmed).

Enter one verification environment. For research spanning multiple environments, use `cross-cutting`; for surveys and analysis papers, use `survey-or-analysis`.

`real-robot-lab`, `field-deployment`, `validated-transfer`, `survey-or-analysis`, `cross-cutting`


## Creating or changing domains

- Define and create a new domain in this file only when "there are multiple papers of the same kind and they cannot be represented by tags."
- Do not change a domain name once papers have been placed in it (if changing it, move all files and update the frontmatter at the same time).
