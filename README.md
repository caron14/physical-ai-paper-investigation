# Physical AI Paper Investigation

A collection of summaries of arXiv papers on physical AI and robotics, organized by research area.

Papers are included only when the work is evaluated on real hardware, tested in a real-world setting, or demonstrates a sim-to-real transfer that was validated on a physical system. Simulation-only studies are not covered. Each summary records only what the paper itself reports; details that could not be confirmed are stated as unconfirmed rather than guessed. Only arXiv papers are included, and each entry links to its arXiv abstract page.

## Areas

| Area | Focus |
|---|---|
| `01-foundations` | Foundations and Surveys |
| `02-perception-and-world-models` | Perception and World Models |
| `03-manipulation-and-grasping` | Manipulation and Grasping |
| `04-locomotion-and-humanoids` | Locomotion and Humanoids |
| `05-navigation-and-mobile-robots` | Navigation and Mobile Robots |
| `06-aerial-underwater-field-robots` | Aerial, Underwater, and Field Robots |
| `07-vision-language-action` | Vision-Language-Action Models |
| `08-sim-to-real-and-robot-learning` | Sim-to-Real and Robot Learning |
| `09-safety-and-human-robot-interaction` | Safety and Human-Robot Interaction |
| `10-multi-robot-systems` | Multi-Robot Systems |

## Best 10

One paper per area, ranked by the strength and scale of its real-hardware evidence and its representativeness within this collection. Numbers below are as reported in the linked summaries.

| Rank | Paper | Area | Why it stands out |
|---|---|---|---|
| 1 | [$π_0$: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164) ([Details](papers/07-vision-language-action/2410.24164-0-a-vision-language-action-flow-model-for-general-robot-cont.md)) | `07-vision-language-action` | Generalist VLA evaluated on single-arm, bimanual, and mobile manipulators, including long-horizon tasks reported to take 5–20 minutes. |
| 2 | [DayDreamer: World Models for Physical Robot Learning](https://arxiv.org/abs/2206.14176) ([Details](papers/02-perception-and-world-models/2206.14176-daydreamer-world-models-for-physical-robot-learning.md)) | `02-perception-and-world-models` | World-model learning directly on four physical robots with no simulator; the quadruped learns to stand and walk within 1 hour and re-adapts after disturbances within 10 minutes. |
| 3 | [Legged Robots that Keep on Learning: Fine-Tuning Locomotion Policies in the Real World](https://arxiv.org/abs/2110.05457) ([Details](papers/04-locomotion-and-humanoids/2110.05457-legged-robots-that-keep-on-learning-fine-tuning-locomotion-p.md)) | `04-locomotion-and-humanoids` | A1 quadruped autonomously fine-tunes locomotion skills on the real robot across indoor terrain and outdoor grass. |
| 4 | [Resilient and Distributed Multi-Robot Visual SLAM: Datasets, Experiments, and Lessons Learned](https://arxiv.org/abs/2304.04362) ([Details](papers/10-multi-robot-systems/2304.04362-resilient-and-distributed-multi-robot-visual-slam-datasets-e.md)) | `10-multi-robot-systems` | Live campus experiments with up to 8 robots; usable trajectory estimates remained for the surviving robots after hardware failures during the run. |
| 5 | [AgniNav: Configuration-Driven Cross-Embodiment Local Planning for Robot Navigation](https://arxiv.org/abs/2606.10903) ([Details](papers/05-navigation-and-mobile-robots/2606.10903-agninav-configuration-driven-cross-embodiment-local-planning.md)) | `05-navigation-and-mobile-robots` | One configuration-driven planner deployed without per-robot retraining on a wheeled robot, a quadruped, and a humanoid: 39/40, 18/20, and 18/20 successes at 30 Hz on Jetson Orin. |
| 6 | [From Grasps to Dexterity: Large-Scale Grasp Pretraining for Dexterous Manipulation](https://arxiv.org/abs/2606.30749) ([Details](papers/03-manipulation-and-grasping/2606.30749-from-grasps-to-dexterity-large-scale-grasp-pretraining-for-d.md)) | `03-manipulation-and-grasping` | 355k grasp trajectories used for pretraining; on the real robot the full-task success rate improved by 33.3 points over DP3. |
| 7 | [ConservationBots: Autonomous Aerial Robot for Fast Robust Wildlife Tracking in Complex Terrains](https://arxiv.org/abs/2308.08104) ([Details](papers/06-aerial-underwater-field-robots/2308.08104-conservationbots-autonomous-aerial-robot-for-fast-robust-wil.md)) | `06-aerial-underwater-field-robots` | Field localization of tagged animals at 34.5±8.5 m error in 231±23 s, plus trials on tagged wombats. |
| 8 | [What Matters for Sim-to-Real Locomotion on Your Newly Built Humanoid](https://arxiv.org/abs/2612.03747) ([Details](papers/08-sim-to-real-and-robot-learning/2612.03747-what-matters-for-sim-to-real-locomotion-on-your-newly-built.md)) | `08-sim-to-real-and-robot-learning` | A single policy transferred with no per-robot tuning to three independently assembled humanoid units and walked omnidirectionally on four floor surfaces. |
| 9 | [A Deployable Architecture for Robot-Mediated Tasks (DART): Evaluation in Socially Assistive Robot-Guided Cognitive Behavioral Therapy Exercises](https://arxiv.org/abs/2609.12349) ([Details](papers/09-safety-and-human-robot-interaction/2609.12349-dart-a-deployable-architecture-for-robot-mediated-tasks.md)) | `09-safety-and-human-robot-interaction` | 103-person laboratory study followed by a 6-week in-home deployment with a socially assistive robot. |
| 10 | [Foundation Models in Robotics: Applications, Challenges, and the Future](https://arxiv.org/abs/2312.07843) ([Details](papers/01-foundations/2312.07843-foundation-models-in-robotics-applications-challenges-and-th.md)) | `01-foundations` | Field-framing survey organizing foundation-model roles across perception, decision-making, and control, with the challenges that remain for deployment. |

## Papers

<!-- PAPER-LIST:START -->
Total registered papers: **100**

### 01. Foundations and Surveys (`01-foundations`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | Data Pyramid for Embodied Manipulation: A Survey | Yifan Ye et al. | [2607.24744](https://arxiv.org/abs/2607.24744) | [Details](papers/01-foundations/2607.24744-data-pyramid-for-embodied-manipulation-a-survey.md) |
| 2026 | Embodied AI for Scientific Discovery: From Physical Action to Scientific Evidence | Wenhao Xu et al. | [2611.04371](https://arxiv.org/abs/2611.04371) | [Details](papers/01-foundations/2611.04371-embodied-ai-for-scientific-discovery-from-physical-action-to.md) |
| 2026 | Physical AI: Concepts, Techniques, and Challenges | Weinan Zhang et al. | [2610.27045](https://arxiv.org/abs/2610.27045) | [Details](papers/01-foundations/2610.27045-physical-ai-concepts-techniques-and-challenges.md) |
| 2026 | The Embodiment Gap in Robot Foundation Models | Yukiyasu Domae et al. | [2608.18433](https://arxiv.org/abs/2608.18433) | [Details](papers/01-foundations/2608.18433-the-embodiment-gap-in-robot-foundation-models.md) |
| 2026 | World Action Models: The Next Frontier in Embodied AI | Siyin Wang et al. | [2605.12090](https://arxiv.org/abs/2605.12090) | [Details](papers/01-foundations/2605.12090-world-action-models-the-next-frontier-in-embodied-ai.md) |
| 2025 | Embodied AI with Foundation Models for Mobile Service Robots: A Systematic Review | Matthew Lisondra et al. | [2505.20503](https://arxiv.org/abs/2505.20503) | [Details](papers/01-foundations/2505.20503-embodied-ai-with-foundation-models-for-mobile-service-robots.md) |
| 2025 | Towards Forceful Robotic Foundation Models: a Literature Survey | William Xie et al. | [2504.11827](https://arxiv.org/abs/2504.11827) | [Details](papers/01-foundations/2504.11827-towards-forceful-robotic-foundation-models-a-literature-surv.md) |
| 2024 | A Survey on Robotics with Foundation Models: toward Embodied AI | Zhiyuan Xu et al. | [2402.02385](https://arxiv.org/abs/2402.02385) | [Details](papers/01-foundations/2402.02385-a-survey-on-robotics-with-foundation-models.md) |
| 2024 | Aligning Cyber Space with Physical World: A Comprehensive Survey on Embodied AI | Yang Liu et al. | [2407.06886](https://arxiv.org/abs/2407.06886) | [Details](papers/01-foundations/2407.06886-aligning-cyber-space-with-physical-world-a-comprehensive-sur.md) |
| 2023 | Foundation Models in Robotics: Applications, Challenges, and the Future | Roya Firoozi et al. | [2312.07843](https://arxiv.org/abs/2312.07843) | [Details](papers/01-foundations/2312.07843-foundation-models-in-robotics-applications-challenges-and-th.md) |

### 02. Perception and World Models (`02-perception-and-world-models`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | A Twin Knows What Pixels Don't: Video Generators as Physically Grounded Robot World Models | Chen Chen et al. | [2612.08422](https://arxiv.org/abs/2612.08422) | [Details](papers/02-perception-and-world-models/2612.08422-a-twin-knows-what-pixels-dont-video-generators-as-physica.md) |
| 2026 | Co-GLANCE: Uncertainty-Aware Active Perception for Heterogeneous Robot Teaming | Michal P. Podolinsky et al. | [2606.09919](https://arxiv.org/abs/2606.09919) | [Details](papers/02-perception-and-world-models/2606.09919-co-glance-uncertainty-aware-active-perception-for-heterogene.md) |
| 2026 | FARM: Reading Failure Signals from the Internal Predictive States of a Frozen Robotic World Model | Haoran Pei et al. | [2609.11445](https://arxiv.org/abs/2609.11445) | [Details](papers/02-perception-and-world-models/2609.11445-farm-reading-failure-signals-from-the-internal-predictive-st.md) |
| 2026 | Failure Detection for Surgical Robot Imitation Policies via Flow-Matching World Modeling | Zhefeng Huang et al. | [2607.27511](https://arxiv.org/abs/2607.27511) | [Details](papers/02-perception-and-world-models/2607.27511-failure-detection-for-surgical-robot-imitation-policies-via.md) |
| 2026 | Foresight: Failure Detection for Long-Horizon Robotic Manipulation with Action-Conditioned World Model Latents | Haoran Zhang et al. | [2606.23085](https://arxiv.org/abs/2606.23085) | [Details](papers/02-perception-and-world-models/2606.23085-foresight-failure-detection-for-long-horizon-robotic-manipul.md) |
| 2026 | H-WM: Robotic Task and Motion Planning Guided by Hierarchical World Model | Jinbang Huang et al. | [2602.11291](https://arxiv.org/abs/2602.11291) | [Details](papers/02-perception-and-world-models/2602.11291-h-wm-robotic-task-and-motion-planning-guided-by-hierarchical.md) |
| 2026 | RISE: Self-Improving Robot Policy with Compositional World Model | Jiazhi Yang et al. | [2602.11075](https://arxiv.org/abs/2602.11075) | [Details](papers/02-perception-and-world-models/2602.11075-rise-self-improving-robot-policy-with-compositional-world.md) |
| 2026 | RoboJEPA: Scaling Robotic Latent World Models | Artem Zholus et al. | [2610.10515](https://arxiv.org/abs/2610.10515) | [Details](papers/02-perception-and-world-models/2610.10515-robojepa-scaling-robotic-latent-world-models.md) |
| 2026 | WEAVER, Better, Faster, Longer: An Effective World Model for Robotic Manipulation | Arnav Kumar Jain et al. | [2606.13672](https://arxiv.org/abs/2606.13672) | [Details](papers/02-perception-and-world-models/2606.13672-weaver-better-faster-longer-an-effective-world-model-for-rob.md) |
| 2022 | DayDreamer: World Models for Physical Robot Learning | Philipp Wu et al. | [2206.14176](https://arxiv.org/abs/2206.14176) | [Details](papers/02-perception-and-world-models/2206.14176-daydreamer-world-models-for-physical-robot-learning.md) |

### 03. Manipulation and Grasping (`03-manipulation-and-grasping`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | A Conversational Framework for Human-Robot Collaborative Manipulation with Distributed Generative AI models | Arash Ghasemzadeh Kakroudi et al. | [2606.06061](https://arxiv.org/abs/2606.06061) | [Details](papers/03-manipulation-and-grasping/2606.06061-a-conversational-framework-for-human-robot-collaborative-man.md) |
| 2026 | BLaFA: Bridging Language to 3D Functional Affordances for Dexterous Robotic Grasping in Tool Use | Fan Yang et al. | [2604.08410](https://arxiv.org/abs/2604.08410) | [Details](papers/03-manipulation-and-grasping/2604.08410-blafa-bridging-language-to-3d-functional-affordances-for-dex.md) |
| 2026 | BiDexGrasp: Coordinated Bimanual Dexterous Grasps across Object Geometries and Sizes | Mu Lin et al. | [2604.06589](https://arxiv.org/abs/2604.06589) | [Details](papers/03-manipulation-and-grasping/2604.06589-bidexgrasp-coordinated-bimanual-dexterous-grasps-across-obje.md) |
| 2026 | Blind Dexterous Grasping via Real2Sim2Real Tactile Policy Learning | Shengcheng Luo et al. | [2606.11767](https://arxiv.org/abs/2606.11767) | [Details](papers/03-manipulation-and-grasping/2606.11767-blind-dexterous-grasping-via-real2sim2real-tactile-policy-le.md) |
| 2026 | CoorGrasp: Coordinated Contact Control for Adaptive Dexterous Grasping Under Uncertainty | Mingrui Yu et al. | [2607.03557](https://arxiv.org/abs/2607.03557) | [Details](papers/03-manipulation-and-grasping/2607.03557-coorgrasp-coordinated-contact-control-for-adaptive-dexterous.md) |
| 2026 | From Grasps to Dexterity: Large-Scale Grasp Pretraining for Dexterous Manipulation | Ying Yuan et al. | [2606.30749](https://arxiv.org/abs/2606.30749) | [Details](papers/03-manipulation-and-grasping/2606.30749-from-grasps-to-dexterity-large-scale-grasp-pretraining-for-d.md) |
| 2026 | MoDex: A Diffusion Policy for Sequential Multi-Object Dexterous Grasping | Haofei Lu et al. | [2606.05407](https://arxiv.org/abs/2606.05407) | [Details](papers/03-manipulation-and-grasping/2606.05407-modex-a-diffusion-policy-for-sequential-multi-object-dextero.md) |
| 2026 | OpenDexGrasp: Open-vocabulary Task-Oriented Dexterous Grasping | Jiyao Zhang et al. | [2609.18117](https://arxiv.org/abs/2609.18117) | [Details](papers/03-manipulation-and-grasping/2609.18117-opendexgrasp-open-vocabulary-task-oriented-dexterous-graspin.md) |
| 2026 | SynManDex: Synthesizing Human-like Dexterous Grasps from Synthetic Human Pre-Grasps | Yanming Shao et al. | [2606.09798](https://arxiv.org/abs/2606.09798) | [Details](papers/03-manipulation-and-grasping/2606.09798-synmandex-synthesizing-human-like-dexterous-grasps-from-synt.md) |
| 2026 | Temporal Visuo-Tactile Learning for Dexterous Grasp Stability | Ken Nakahara et al. | [2610.10283](https://arxiv.org/abs/2610.10283) | [Details](papers/03-manipulation-and-grasping/2610.10283-temporal-visuo-tactile-learning-for-dexterous-grasp-stabilit.md) |

### 04. Locomotion and Humanoids (`04-locomotion-and-humanoids`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | FRoM-W1: Towards General Humanoid Whole-Body Control with Language Instructions | Peng Li et al. | [2601.12799](https://arxiv.org/abs/2601.12799) | [Details](papers/04-locomotion-and-humanoids/2601.12799-from-w1-towards-general-humanoid-whole-body-control-with-lan.md) |
| 2026 | Locomotion Beyond Feet | Tae Hoon Yang et al. | [2601.03607](https://arxiv.org/abs/2601.03607) | [Details](papers/04-locomotion-and-humanoids/2601.03607-locomotion-beyond-feet.md) |
| 2026 | Open-DiffLoco: Open-Source Differentiable Learning for Deployable Blind Quadruped Locomotion | Martin Opat | [2608.02069](https://arxiv.org/abs/2608.02069) | [Details](papers/04-locomotion-and-humanoids/2608.02069-open-diffloco-open-source-differentiable-learning-for-deploy.md) |
| 2026 | SENSE-STEP: Learning Sim-to-Real Locomotion for a Sensory-Enabled Soft Quadruped Robot | Storm de Kam et al. | [2602.13078](https://arxiv.org/abs/2602.13078) | [Details](papers/04-locomotion-and-humanoids/2602.13078-sense-step-learning-sim-to-real-locomotion-for-a-sensory-ena.md) |
| 2026 | SHOES: Sim-to-real Hardware-adaptation via On-policy Expansion of Skills for Legged Robots | Kota Tsuruhara et al. | [2610.16457](https://arxiv.org/abs/2610.16457) | [Details](papers/04-locomotion-and-humanoids/2610.16457-shoes-sim-to-real-hardware-adaptation-via-on-policy-expansio.md) |
| 2026 | TOLEBI: Learning Fault-Tolerant Bipedal Locomotion via Online Status Estimation and Fallibility Rewards | Hokyun Lee et al. | [2602.05596](https://arxiv.org/abs/2602.05596) | [Details](papers/04-locomotion-and-humanoids/2602.05596-tolebi-learning-fault-tolerant-bipedal-locomotion-via-online.md) |
| 2025 | End-to-End Multi-Task Policy Learning from NMPC for Quadruped Locomotion | Anudeep Sajja et al. | [2505.08574](https://arxiv.org/abs/2505.08574) | [Details](papers/04-locomotion-and-humanoids/2505.08574-end-to-end-multi-task-policy-learning-from-nmpc-for-quadrupe.md) |
| 2025 | Gait in Eight: Efficient On-Robot Learning for Omnidirectional Quadruped Locomotion | Nico Bohlinger et al. | [2503.08375](https://arxiv.org/abs/2503.08375) | [Details](papers/04-locomotion-and-humanoids/2503.08375-gait-in-eight-efficient-on-robot-learning-for-omnidirectiona.md) |
| 2021 | Legged Robots that Keep on Learning: Fine-Tuning Locomotion Policies in the Real World | Laura Smith et al. | [2110.05457](https://arxiv.org/abs/2110.05457) | [Details](papers/04-locomotion-and-humanoids/2110.05457-legged-robots-that-keep-on-learning-fine-tuning-locomotion-p.md) |
| 2019 | Highly Dynamic Quadruped Locomotion via Whole-Body Impulse Control and Model Predictive Control | Donghyun Kim et al. | [1909.06586](https://arxiv.org/abs/1909.06586) | [Details](papers/04-locomotion-and-humanoids/1909.06586-highly-dynamic-quadruped-locomotion-via-whole-body-impulse-c.md) |

### 05. Navigation and Mobile Robots (`05-navigation-and-mobile-robots`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | AgniNav: Configuration-Driven Cross-Embodiment Local Planning for Robot Navigation | Tianhao Zang et al. | [2606.10903](https://arxiv.org/abs/2606.10903) | [Details](papers/05-navigation-and-mobile-robots/2606.10903-agninav-configuration-driven-cross-embodiment-local-planning.md) |
| 2026 | Can Causal Models Enhance Robot Navigation? Online Causal Adaptation for Real-Robot Navigation | Zhitao Liang et al. | [2606.15691](https://arxiv.org/abs/2606.15691) | [Details](papers/05-navigation-and-mobile-robots/2606.15691-can-causal-models-enhance-robot-navigation-online-causal-ada.md) |
| 2026 | EasyNav: A Modular Architecture for Real-Time Navigation Across Heterogeneous Robot Environments | Francisco Martín Rico et al. | [2611.19894](https://arxiv.org/abs/2611.19894) | [Details](papers/05-navigation-and-mobile-robots/2611.19894-easynav-a-modular-architecture-for-real-time-navigation-acro.md) |
| 2026 | GLST: Global-Local Spatio-Temporal Memory Decomposition Framework for Online Chained-Goal Navigation | Yousef Liang et al. | [2610.17927](https://arxiv.org/abs/2610.17927) | [Details](papers/05-navigation-and-mobile-robots/2610.17927-glst-global-local-spatio-temporal-memory-decomposition-frame.md) |
| 2026 | Navigating Robots from Unknown and Uncalibrated Exocentric Cameras via Map Estimation | Raul Steinmetz et al. | [2611.23894](https://arxiv.org/abs/2611.23894) | [Details](papers/05-navigation-and-mobile-robots/2611.23894-navigating-robots-from-unknown-and-uncalibrated-exocentric-c.md) |
| 2026 | STR Robot: Design of an Autonomous Mobile Robot from Simulation to Reality | Vinh Nguyen et al. | [2605.28110](https://arxiv.org/abs/2605.28110) | [Details](papers/05-navigation-and-mobile-robots/2605.28110-str-robot-design-of-an-autonomous-mobile-robot-from-simulati.md) |
| 2026 | TRACE: Coverage Path Planning for Unknown Environments Using Hierarchical Coverage Tree | Zongyuan Shen et al. | [2609.21777](https://arxiv.org/abs/2609.21777) | [Details](papers/05-navigation-and-mobile-robots/2609.21777-trace-coverage-path-planning-for-unknown-environments-using.md) |
| 2025 | Designing Control Barrier Function via Probabilistic Enumeration for Safe Reinforcement Learning Navigation | Luca Marzari et al. | [2504.21643](https://arxiv.org/abs/2504.21643) | [Details](papers/05-navigation-and-mobile-robots/2504.21643-designing-control-barrier-function-via-probabilistic-enumera.md) |
| 2025 | Dual-BEV Nav: Dual-layer BEV-based Heuristic Path Planning for Robotic Navigation in Unstructured Outdoor Environments | Jianfeng Zhang et al. | [2501.18351](https://arxiv.org/abs/2501.18351) | [Details](papers/05-navigation-and-mobile-robots/2501.18351-dual-bev-nav-dual-layer-bev-based-heuristic-path-planning-fo.md) |
| 2025 | Sim-to-Real Transfer for Mobile Robots with Reinforcement Learning: from NVIDIA Isaac Sim to Gazebo and Real ROS 2 Robots | Sahar Salimpour et al. | [2501.02902](https://arxiv.org/abs/2501.02902) | [Details](papers/05-navigation-and-mobile-robots/2501.02902-sim-to-real-transfer-for-mobile-robots-with-reinforcement-le.md) |

### 06. Aerial, Underwater, and Field Robots (`06-aerial-underwater-field-robots`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | An Autonomous Sea Turtle Robot that Follows Marine Animals | Zach J. Patterson et al. | [2602.21389](https://arxiv.org/abs/2602.21389) | [Details](papers/06-aerial-underwater-field-robots/2602.21389-an-autonomous-sea-turtle-robot-that-follows-marine-animals.md) |
| 2026 | AsterNav: Autonomous Aerial Robot Navigation In Darkness Using Passive Computation | Deepak Singh et al. | [2601.17550](https://arxiv.org/abs/2601.17550) | [Details](papers/06-aerial-underwater-field-robots/2601.17550-asternav-autonomous-aerial-robot-navigation-in-darkness-usin.md) |
| 2026 | SURA: A Modular and Reconfigurable Architecture for Heterogeneous Surface and Underwater Robotic Systems | Salvador Lopez-Barajas et al. | [2612.11216](https://arxiv.org/abs/2612.11216) | [Details](papers/06-aerial-underwater-field-robots/2612.11216-sura-a-modular-and-reconfigurable-architecture-for-heterogen.md) |
| 2025 | AgriCruiser: An Open Source Agriculture Robot for Over-the-row Navigation | Kenny Truong et al. | [2509.25056](https://arxiv.org/abs/2509.25056) | [Details](papers/06-aerial-underwater-field-robots/2509.25056-agricruiser-an-open-source-agriculture-robot-for-over-the.md) |
| 2025 | An Open Toolkit for Underwater Field Robotics | Giacomo Picardi et al. | [2512.15597](https://arxiv.org/abs/2512.15597) | [Details](papers/06-aerial-underwater-field-robots/2512.15597-an-open-toolkit-for-underwater-field-robotics.md) |
| 2025 | FLOAT Drone: A Fully-actuated Coaxial Aerial Robot for Close-Proximity Operations | Junxiao Lin et al. | [2503.00785](https://arxiv.org/abs/2503.00785) | [Details](papers/06-aerial-underwater-field-robots/2503.00785-float-drone-a-fully-actuated-coaxial-aerial-robot-for-close.md) |
| 2025 | Learning Agile Tensile Perching for Aerial Robots from Demonstrations | Kangle Yuan et al. | [2507.06172](https://arxiv.org/abs/2507.06172) | [Details](papers/06-aerial-underwater-field-robots/2507.06172-learning-agile-tensile-perching-for-aerial-robots-from-demon.md) |
| 2024 | OmniNxt: A Fully Open-source and Compact Aerial Robot with Omnidirectional Visual Perception | Peize Liu et al. | [2403.20085](https://arxiv.org/abs/2403.20085) | [Details](papers/06-aerial-underwater-field-robots/2403.20085-omninxt-a-fully-open-source-and-compact-aerial-robot-with-om.md) |
| 2023 | ConservationBots: Autonomous Aerial Robot for Fast Robust Wildlife Tracking in Complex Terrains | Fei Chen et al. | [2308.08104](https://arxiv.org/abs/2308.08104) | [Details](papers/06-aerial-underwater-field-robots/2308.08104-conservationbots-autonomous-aerial-robot-for-fast-robust-wil.md) |
| 2022 | Path and trajectory planning of a tethered UAV-UGV marsupial robotic system | S. Martínez-Rozas et al. | [2204.01828](https://arxiv.org/abs/2204.01828) | [Details](papers/06-aerial-underwater-field-robots/2204.01828-path-and-trajectory-planning-of-a-tethered-uav-ugv-marsupial.md) |

### 07. Vision-Language-Action Models (`07-vision-language-action`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | Green-VLA: Staged Vision-Language-Action Model for Generalist Robots | I. Apanasevich et al. | [2602.00919](https://arxiv.org/abs/2602.00919) | [Details](papers/07-vision-language-action/2602.00919-green-vla-staged-vision-language-action-model-for-generalist.md) |
| 2026 | PEAfowl: Perception-Enhanced Multi-View Vision-Language-Action for Bimanual Manipulation | Qingyu Fan et al. | [2601.17885](https://arxiv.org/abs/2601.17885) | [Details](papers/07-vision-language-action/2601.17885-peafowl-perception-enhanced-multi-view-vision-language-actio.md) |
| 2025 | AutoEval: Autonomous Evaluation of Generalist Robot Manipulation Policies in the Real World | Zhiyuan Zhou et al. | [2503.24278](https://arxiv.org/abs/2503.24278) | [Details](papers/07-vision-language-action/2503.24278-autoeval-autonomous-evaluation-of-generalist-robot-manipulat.md) |
| 2025 | RoboArena: Distributed Real-World Evaluation of Generalist Robot Policies | Pranav Atreya et al. | [2506.18123](https://arxiv.org/abs/2506.18123) | [Details](papers/07-vision-language-action/2506.18123-roboarena-distributed-real-world-evaluation-of-generalist-ro.md) |
| 2025 | Scalable Vision-Language-Action Model Pretraining for Robotic Manipulation with Real-Life Human Activity Videos | Qixiu Li et al. | [2510.21571](https://arxiv.org/abs/2510.21571) | [Details](papers/07-vision-language-action/2510.21571-scalable-vision-language-action-model-pretraining-for-roboti.md) |
| 2025 | SpatialVLA: Exploring Spatial Representations for Visual-Language-Action Model | Delin Qu et al. | [2501.15830](https://arxiv.org/abs/2501.15830) | [Details](papers/07-vision-language-action/2501.15830-spatialvla-exploring-spatial-representations-for-visual-lang.md) |
| 2024 | $π_0$: A Vision-Language-Action Flow Model for General Robot Control | Kevin Black et al. | [2410.24164](https://arxiv.org/abs/2410.24164) | [Details](papers/07-vision-language-action/2410.24164-0-a-vision-language-action-flow-model-for-general-robot-cont.md) |
| 2024 | CogACT: A Foundational Vision-Language-Action Model for Synergizing Cognition and Action in Robotic Manipulation | Qixiu Li et al. | [2411.19650](https://arxiv.org/abs/2411.19650) | [Details](papers/07-vision-language-action/2411.19650-cogact-a-foundational-vision-language-action-model-for-syner.md) |
| 2024 | TinyVLA: Towards Fast, Data-Efficient Vision-Language-Action Models for Robotic Manipulation | Junjie Wen et al. | [2409.12514](https://arxiv.org/abs/2409.12514) | [Details](papers/07-vision-language-action/2409.12514-tinyvla-towards-fast-data-efficient-vision-language-action-m.md) |
| 2024 | What Matters in Building Vision-Language-Action Models for Generalist Robots | Xinghang Li et al. | [2412.14058](https://arxiv.org/abs/2412.14058) | [Details](papers/07-vision-language-action/2412.14058-what-matters-in-building-vision-language-action-models-for-g.md) |

### 08. Sim-to-Real and Robot Learning (`08-sim-to-real-and-robot-learning`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | Approximate Imitation Learning for Event-based Quadrotor Flight in Cluttered Environments | Nico Messikommer et al. | [2603.07578](https://arxiv.org/abs/2603.07578) | [Details](papers/08-sim-to-real-and-robot-learning/2603.07578-approximate-imitation-learning-for-event-based-quadrotor-fli.md) |
| 2026 | ExoGS: A 4D Real-to-Sim-to-Real Framework for Scalable Manipulation Data Collection | Yiming Wang et al. | [2601.18629](https://arxiv.org/abs/2601.18629) | [Details](papers/08-sim-to-real-and-robot-learning/2601.18629-exogs-a-4d-real-to-sim-to-real-framework-for-scalable-manipu.md) |
| 2026 | ExpertGen: Scalable Sim-to-Real Expert Policy Learning from Imperfect Behavior Priors | Zifan Xu et al. | [2603.15956](https://arxiv.org/abs/2603.15956) | [Details](papers/08-sim-to-real-and-robot-learning/2603.15956-expertgen-scalable-sim-to-real-expert-policy-learning-from-i.md) |
| 2026 | Residual Reinforcement Learning for Visual Servo Control with Zero-Shot Sim-to-Real Transfer | Mahdi Nobar et al. | [2611.19318](https://arxiv.org/abs/2611.19318) | [Details](papers/08-sim-to-real-and-robot-learning/2611.19318-residual-reinforcement-learning-for-visual-servo-control-wit.md) |
| 2026 | RoboPSer: Reliable and Diverse Robotic Pen Spinning via Guided Model-to-Policy Refinement | Xueyi Liu et al. | [2611.41908](https://arxiv.org/abs/2611.41908) | [Details](papers/08-sim-to-real-and-robot-learning/2611.41908-robopser-reliable-and-diverse-robotic-pen-spinning-via-guide.md) |
| 2026 | Sim-to-Real Room-Mediated Object-Goal Navigation with ROS 2 and Nav2 | Matthew Chua et al. | [2611.19720](https://arxiv.org/abs/2611.19720) | [Details](papers/08-sim-to-real-and-robot-learning/2611.19720-sim-to-real-room-mediated-object-goal-navigation-with-ros-2.md) |
| 2026 | SimRetract: Zero-Shot Sim-to-Real Robotic Assistance for Retractor Take-Over in Open Surgery | Xucheng Wang et al. | [2610.38234](https://arxiv.org/abs/2610.38234) | [Details](papers/08-sim-to-real-and-robot-learning/2610.38234-simretract-zero-shot-sim-to-real-robotic-assistance-for-retr.md) |
| 2026 | Squint: Fast Visual Reinforcement Learning for Sim-to-Real Robotics | Abdulaziz Almuzairee et al. | [2602.21203](https://arxiv.org/abs/2602.21203) | [Details](papers/08-sim-to-real-and-robot-learning/2602.21203-squint-fast-visual-reinforcement-learning-for-sim-to-real-ro.md) |
| 2026 | What Matters for Sim-to-Real Locomotion on Your Newly Built Humanoid | Ariel Bowen Hu et al. | [2612.03747](https://arxiv.org/abs/2612.03747) | [Details](papers/08-sim-to-real-and-robot-learning/2612.03747-what-matters-for-sim-to-real-locomotion-on-your-newly-built.md) |
| 2026 | Zero-Shot Sim-to-Real Robot Learning: A Dexterous Manipulation Study on Reactive Catching | Kejia Ren et al. | [2605.09789](https://arxiv.org/abs/2605.09789) | [Details](papers/08-sim-to-real-and-robot-learning/2605.09789-zero-shot-sim-to-real-robot-learning-a-dexterous-manipulatio.md) |

### 09. Safety and Human-Robot Interaction (`09-safety-and-human-robot-interaction`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | "The Robot Was Listening to Me": Exploring Neurodivergent Users as Teachers in LLM-Powered Human-Robot Collaboration | Seungwan Jin et al. | [2612.09151](https://arxiv.org/abs/2612.09151) | [Details](papers/09-safety-and-human-robot-interaction/2612.09151-the-robot-was-listening-to-me-exploring-neurodivergent-users.md) |
| 2026 | A Deployable Architecture for Robot-Mediated Tasks (DART): Evaluation in Socially Assistive Robot-Guided Cognitive Behavioral Therapy Exercises | Mina Kian et al. | [2609.12349](https://arxiv.org/abs/2609.12349) | [Details](papers/09-safety-and-human-robot-interaction/2609.12349-dart-a-deployable-architecture-for-robot-mediated-tasks.md) |
| 2026 | Distance Field Driven Reinforcement Learning for Reactive and Robust Collision Avoidance | Taiga Ikeshima et al. | [2610.29452](https://arxiv.org/abs/2610.29452) | [Details](papers/09-safety-and-human-robot-interaction/2610.29452-distance-field-driven-reinforcement-learning-for-reactive-an.md) |
| 2026 | Examining the Difference in Human Behavior Between Virtual and Real-World Human-Robot Teaming | Sean Dallas et al. | [2609.18900](https://arxiv.org/abs/2609.18900) | [Details](papers/09-safety-and-human-robot-interaction/2609.18900-examining-the-difference-in-human-behavior-between-virtual-a.md) |
| 2026 | From Social Reasoning to Embodied Interaction: An Agentic Framework for Social Robots | Ziyu Cheng et al. | [2610.05964](https://arxiv.org/abs/2610.05964) | [Details](papers/09-safety-and-human-robot-interaction/2610.05964-from-social-reasoning-to-embodied-interaction-an-agentic-fra.md) |
| 2026 | Learning from Demonstrations Meets Symbolic Control - A Supervisory Control Architecture for Formal Certification of Learned Motion | Ashok Kumar et al. | [2610.19815](https://arxiv.org/abs/2610.19815) | [Details](papers/09-safety-and-human-robot-interaction/2610.19815-learning-from-demonstrations-meets-symbolic-control-a-superv.md) |
| 2026 | PRESAGE: Predictive RErouting for Safe Action GEneration | Gabriel Peixoto de Carvalho et al. | [2612.14886](https://arxiv.org/abs/2612.14886) | [Details](papers/09-safety-and-human-robot-interaction/2612.14886-presage-predictive-rerouting-for-safe-action-generation.md) |
| 2026 | Safe Recovery from Uncertainty for Learned Robot Policies using Jacobian Descent | Wilbert Peter Empleo et al. | [2612.03427](https://arxiv.org/abs/2612.03427) | [Details](papers/09-safety-and-human-robot-interaction/2612.03427-safe-recovery-from-uncertainty-for-learned-robot-policies-us.md) |
| 2026 | Social Harness: Continual Self-Improvement for Robot Social Intelligence | Dong Won Lee et al. | [2612.08766](https://arxiv.org/abs/2612.08766) | [Details](papers/09-safety-and-human-robot-interaction/2612.08766-social-harness-continual-self-improvement-for-robot-social-i.md) |
| 2026 | Towards Reliable Underwater Diver-Robot Interaction: Gesture Design, Interaction Logic, and Real-World Evaluation | Yingqi Liu et al. | [2609.23392](https://arxiv.org/abs/2609.23392) | [Details](papers/09-safety-and-human-robot-interaction/2609.23392-towards-reliable-underwater-diver-robot-interaction-gesture.md) |

### 10. Multi-Robot Systems (`10-multi-robot-systems`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | A Practical Framework of Key Performance Indicators for Multi-Robot Lunar and Planetary Field Tests | Julia Richter et al. | [2601.20529](https://arxiv.org/abs/2601.20529) | [Details](papers/10-multi-robot-systems/2601.20529-a-practical-framework-of-key-performance-indicators-for-mult.md) |
| 2026 | Learning Multi-Agent Task Assignment and Navigation in the Factory: from Simulation to Real Robots | Abdalwhab Bakheet Mohamed Abdalwhab et al. | [2609.14567](https://arxiv.org/abs/2609.14567) | [Details](papers/10-multi-robot-systems/2609.14567-learning-multi-agent-task-assignment-and-navigation-in-the-f.md) |
| 2026 | RoboFACTS: A Declarative Experiment Design Framework for Multi-Robot Trials in Simulation and on Hardware | Alejandro Lorite-Mora | [2611.35798](https://arxiv.org/abs/2611.35798) | [Details](papers/10-multi-robot-systems/2611.35798-robofacts-a-declarative-experiment-design-framework-for-mult.md) |
| 2026 | SKiD-SLAM: Resource-Aware Distributed Multi-Robot LiDAR SLAM for Planetary Missions with Field Deployments at Analog Sites | Hogyun Kim et al. | [2610.38141](https://arxiv.org/abs/2610.38141) | [Details](papers/10-multi-robot-systems/2610.38141-skid-slam-resource-aware-distributed-multi-robot-lidar-slam.md) |
| 2025 | Compositional Coordination for Multi-Robot Teams with Large Language Models | Zhehui Huang et al. | [2507.16068](https://arxiv.org/abs/2507.16068) | [Details](papers/10-multi-robot-systems/2507.16068-compositional-coordination-for-multi-robot-teams-with-large.md) |
| 2025 | Few-Shot Demonstration-Driven Task Coordination and Trajectory Execution for Multi-Robot Systems | Taehyeon Kim et al. | [2510.15686](https://arxiv.org/abs/2510.15686) | [Details](papers/10-multi-robot-systems/2510.15686-few-shot-demonstration-driven-task-coordination-and-trajecto.md) |
| 2024 | Coordinated Multi-Robot Navigation with Formation Adaptation | Zihao Deng et al. | [2404.01618](https://arxiv.org/abs/2404.01618) | [Details](papers/10-multi-robot-systems/2404.01618-coordinated-multi-robot-navigation-with-formation-adaptation.md) |
| 2024 | MR.CAP: Multi-Robot Joint Control and Planning for Object Transport | Hussein Ali Jaafar et al. | [2401.11634](https://arxiv.org/abs/2401.11634) | [Details](papers/10-multi-robot-systems/2401.11634-mr-cap-multi-robot-joint-control-and-planning-for-object-tra.md) |
| 2024 | Multi-Agent Path Finding with Real Robot Dynamics and Interdependent Tasks for Automated Warehouses | Vassilissa Lehoux-Lebacque et al. | [2408.14527](https://arxiv.org/abs/2408.14527) | [Details](papers/10-multi-robot-systems/2408.14527-multi-agent-path-finding-with-real-robot-dynamics-and-interd.md) |
| 2023 | Resilient and Distributed Multi-Robot Visual SLAM: Datasets, Experiments, and Lessons Learned | Yulun Tian et al. | [2304.04362](https://arxiv.org/abs/2304.04362) | [Details](papers/10-multi-robot-systems/2304.04362-resilient-and-distributed-multi-robot-visual-slam-datasets-e.md) |
<!-- PAPER-LIST:END -->
