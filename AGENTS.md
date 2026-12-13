# AGENTS.md — Instructions for LLMs working in this repository

This file is the authoritative source of instructions for this repository
(`CLAUDE.md` merely references it).
Before working, be sure to read `docs/taxonomy.md`, `docs/inclusion-criteria.md`, and `templates/paper.md`.

## 1. Eligibility criteria (mandatory)

- Only **arXiv papers** are eligible. Do not register papers or articles from sources other than arXiv.
- Only papers whose **main theme is Physical AI**. Target robots / embodied systems operating in physical environments (real robots, drones, mobile robots, etc.), and only research accompanied by verification through real-robot evaluation, real-world deployment, or verified sim-to-real transfer. Simulation-only benchmarks / performance evaluations are out of scope unless a connection to real-robot verification can be confirmed.
- Do not store PDF bodies. Record only links to `https://arxiv.org/abs/<arxiv_id>`.

## 2. Truthfulness (mandatory, no fabrication)

- Fetch and verify the arXiv abs page before writing `arxiv_id` / title / authors / year. Do not write values that cannot be confirmed.
- Describe a paper's claims, evaluation results, and numbers only within the scope confirmed on the abs page (and, if necessary, the full text). State unconfirmed items explicitly as "Not confirmed" and do not fill them by guessing.
  In particular, do not assert "verified on real hardware" unless it is stated in the summary. Do not write simulation results as if they were real-hardware results.
- Do not register the same `arxiv_id` twice. Before adding a paper, search `papers/index.yaml` and the `papers/` directory to check for duplicates.

## 3. File conventions

- Location: `papers/<domain>/<arxiv-id-without-version>-<english-slug>.md`
- Required frontmatter (YAML) fields: `arxiv_id`, `arxiv_version`, `title`, `authors`, `year`,
  `domain`, `robot_type`, `evidence_setting`, `tags`, `status`, `url`
  - `robot_type` is one category from `docs/taxonomy.md` (if it spans multiple types, use `cross-cutting`).
  - `evidence_setting` is one category from `docs/taxonomy.md` (only within the scope confirmed in the abs page / full text. Do not guess unconfirmed items).
- Body: use the fixed headings from `templates/paper.md` verbatim (do not change heading names).
- `domain` is exactly one of the 10 domains defined in `docs/taxonomy.md`. Cross-cutting themes go in `tags`.

## 4. Parallel investigation using subagents

- Investigations follow the Wave structure in `docs/execution.md`: Scout (candidate search) -> Researcher (writing) -> Verifier (verification) -> Integrator (aggregation).
- **Only the integrator (main session) may edit the README paper list and `papers/index.yaml`.** Subagents write only their assigned paper files (the authority matrix is in `docs/execution.md`).
- Do not hand-edit aggregated output; generate it with `scripts/build_index.py` and validate it with `scripts/validate.py`.

## 5. Execution commands (OpenCode)

- `/physical-investigate <target number of papers per domain>` — launch the overall parallel investigation (`.opencode/commands/physical-investigate.md`)
- `/physical-aggregate` — regenerate the index.yaml / README paper list and validate it (`.opencode/commands/physical-aggregate.md`)

## 6. Scope boundaries

- Papers whose main theme is generic ML operations/lifecycle management (MLOps/LLMOps) or embedding into a specific industry's business processes as a demonstrated case (industrial use of Agentic AI) are out of scope.
- Register only research whose main contribution is a robot / embodied system's capability itself, or real-hardware verification / deployment itself. Field sites such as manufacturing, agriculture, and construction can be in scope, but if the focus is business outcomes or adoption insights, the paper is out of scope.

## Language policy (mandatory)

- All text in this repository must be written in English only. This applies to every tracked file: AGENTS.md/CLAUDE.md, README prose, docs/, templates/, .opencode/ definitions, scripts (comments, docstrings, and messages), configuration files, and paper summaries.
- Do not leave Japanese (or other non-English) text in any tracked file. Render proper nouns that have no standard English form with their official English name or a romaji transliteration.
- Write unconfirmed information as "Not confirmed"; never fill gaps by guessing.
- Code identifiers, paths, commands, URLs, arXiv IDs, and original paper titles and author names remain unchanged.
- Gitignored `working/` intermediates and `__pycache__/` are out of scope.
