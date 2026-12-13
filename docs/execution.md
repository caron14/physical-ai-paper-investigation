# Execution design for parallel investigations (execution)

The investigation launches Subagents in a Wave structure with maximum parallelism from the main session (Orchestrator), and centralizes only aggregation in the main session, thereby increasing the count while preventing file conflicts and duplicate registrations.

## 1. Roles

| Role | Responsible | Write permission |
|---|---|---|
| Orchestrator / Integrator | Main session | Everything (ledgers, `papers/index.yaml`, README paper list) |
| Scout | Subagent (read-only) | None. Returns only a candidate list as structured text |
| Researcher | Subagent | Only the assigned paper files |
| Verifier | Subagent (read-only) | None. Returns only judgment results as structured text |

The definitions in OpenCode are `.opencode/agents/physical-{scout,researcher,verifier}.md`,
and the launch command is `.opencode/commands/physical-investigate.md` (argument `$1` = target count per domain).
**Run the command in the main session** (some environments cannot launch grandchild Subagents from a child session,
and aggregation writes are concentrated in the main session, so do not set `subagent: true`).

## 2. Wave structure

```text
Wave 0  Scaffold   Orchestrator prepares the skeleton and ledgers (done: the initial file set of this repository)
Wave 1  Scout      Launch 20 Scouts (10 domains x 2 angles) in full parallel
Wave 1.5 Assignment Orchestrator deduplicates and judges candidates for adoption, and creates ledgers (working/)
Wave 2  Researcher Launch in parallel in batches of 3 papers/agent (assignment IDs and output paths are fixed in the ledger)
Wave 3  Verifier   Verify in parallel, 1 domain/agent (a different agent from the authoring agent is responsible)
Wave 4  Repair     Reassign returned items in parallel (up to 2 rounds)
Wave 5  Aggregate  Orchestrator aggregates and verifies with build_index.py / validate.py (serial)
```

The principle of parallelization is to make dependencies only between Waves, and to decompose tasks within a Wave into tasks that do not interfere with each other.

## 3. Wave 1: Scout assignments (domain x angle A/B)

Explore one domain from two angles, "task terms (A)" and "method terms (B)", to increase recall. Duplicates are removed in Wave 1.5.
Constrain all queries with a real-robot context to reduce contamination by simulation-only papers. Adoption judgment uses the checklist in `docs/inclusion-criteria.md` (is it Physical AI / does it have real-robot evidence / can the verification environment be identified?).

| domain | Angle A (task terms) | Angle B (method terms) |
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

Each Scout returns candidates verified on the abs page, using as a guideline "adopted candidates = target count, reserves = at least 60% of the target count."
The more reserves there are, the more easily they can be used to replenish when a Researcher rejects a candidate, without going through Wave 1.5.

In Wave 1.5, in addition to Scout results, candidates can be supplemented mechanically with `scripts/arxiv_search.py` (arXiv API, standard library only).
Example: `python3 scripts/arxiv_search.py --domain 01-foundations --angle A --max-results 50`; all 20 queries use `--all-presets`.
Output is `working/arxiv-search/results.json` (gitignored), and registered IDs are marked with `existing: true`.
Do not judge from these results alone whether a candidate meets the inclusion criteria; always verify on the abs page and apply the checklist.
The default request interval is 3 seconds (with exponential backoff and retry on 429/503) -- fetching is done serially, while selection, authoring, and verification are parallelized.

## 4. Write-permission matrix (core of conflict prevention)

| File | Scout | Researcher | Verifier | Orchestrator |
|---|---|---|---|---|
| `papers/<domain>/<id>-<slug>.md` (assigned items only) | - | Yes | - | Yes |
| `papers/index.yaml` | - | - | - | Yes (generated) |
| `README.md` paper list | - | - | - | Yes (generated) |
| `working/runs/<run>/` ledgers | - | - | - | Yes |
| Everything else | - | - | - | Yes |

Researchers are assigned domains, IDs, and output paths that are mutually disjoint in the ledger, so they do not conflict even in parallel.

## 5. How instructions are passed (3 layers)

1. **Persistent layer**: `AGENTS.md` / `docs/taxonomy.md` / `docs/inclusion-criteria.md` / `templates/paper.md`
   (read first by all Subagents; `.opencode/agents/physical-*.md` define references to these and permissions)
2. **Launch layer**: `.opencode/commands/physical-investigate.md` (argument `$1` = target count per domain)
3. **Assignment layer**: self-contained prompts to Subagents. The Orchestrator fills in the placeholders (`{{DOMAIN}}`, `{{ARXIV_IDS}}`, `{{OUTPUT_PATHS}}`, etc.) in the templates in `docs/prompts/{scout,researcher,verifier}.md` and passes them.
   Sub-sessions do not carry context back, so make each prompt, on its own, clear about "which files to read, how to verify, output format, and prohibitions."

Skeleton of the prompt for a Researcher:

```text
You are a Researcher Subagent. First read AGENTS.md, docs/taxonomy.md,
docs/inclusion-criteria.md, and templates/paper.md.
Target domain: {{DOMAIN}}
Assigned papers (arxiv_id and output path are fixed; do not change them):
- {{ARXIV_ID}} -> papers/{{DOMAIN}}/{{FILENAME}}
For each ID, fetch https://arxiv.org/abs/{{ARXIV_ID}} to verify it, and
write it following the template only if it meets the inclusion criteria. If it does not meet them, do not create a file and report the rejection reason.
Do not edit README.md or papers/index.yaml. Report in the format of docs/prompts/researcher.md.
```

## 6. Ledgers (working/runs/<run-id>/, outside Git management)

Only the Orchestrator writes these; they are used for state management across Waves.

- `candidates.yaml`: Scout candidates (id, title, authors, year, domain, proposed robot_type, proposed evidence_setting, proposed tags, adopted/reserve/rejected and reason)
- `assignments.yaml`: Researcher assignments (batch number, list of assigned IDs, output paths, status)
- `verifications.yaml`: Verifier judgments (pass / returned and reason)

## 7. Quality gates and failure handling

- Researcher rejects a candidate based on the inclusion criteria -> replenish from reserves within the same Wave (if replenishment is not possible, report the shortfall for that portion)
- Verifier returns an item -> reassign only the relevant file to a different Researcher for correction (up to 2 rounds; record any excess beyond that in the ledger as adoption deferred)
- Detection of a duplicate `arxiv_id` (validate.py) -> adopt the later one, and the integrator removes the duplicate file
- Always run `python3 scripts/validate.py` before aggregation, and inspect required fields, duplicates, and domain/file-path agreement

## 8. Levers for maximizing the count

- Parallelize exploration by domain x angle into 20 parallel searches to reduce missed candidates
- Secure reserves of at least 60% of the adoption slots, and replenish shortfalls from rejections immediately
- Fix the Researcher batch size at 3 papers (1 paper/person has large assignment overhead, and more than 5 tends to reduce verification accuracy)
- Also parallelize the Verifier by domain, so authoring and verification proceed simultaneously
- Script aggregation and verification to minimize the Orchestrator's serial work
