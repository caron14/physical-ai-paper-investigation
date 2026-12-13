# Inclusion criteria

## Mandatory conditions (register only papers meeting all of them)

1. **It is an arXiv paper**: its existence can be confirmed at `https://arxiv.org/abs/<id>` and it is accessible to anyone.
2. **Physical AI is the main theme**: only research targeting robots/embodied systems that operate in physical environments (real robots, drones, mobile robots, etc.) and accompanied by verification through real-robot evaluation, real-world deployment, or demonstrated sim-to-real transfer. Simulation-only benchmarks/performance evaluations are out of scope unless a connection to real-robot verification can be confirmed.
- **There is evidence on a real robot**: evaluation on a real robot, real-world (field) deployment, or sim-to-real transfer verified on a real robot can be confirmed in the abstract (and, if necessary, the full text). Claims based solely on simulation are not eligible (surveys are eligible as `01-foundations` only when they organize cases/findings of real-robot verification).
  - **It targets a physical system**: the research concerns an embodied system such as an actual robot, drone, or vehicle operating in a physical environment. Research targeting only agents in information space is not included.
3. **It is not a duplicate**: the same `arxiv_id` does not already exist in `papers/index.yaml`.

## Handling of "Physical AI"

Refers to research targeting embodied systems (robots, drones, moving bodies, etc.) that perceive a physical environment and take physical actions.
Simulation may be included as a means of learning/evaluation, but inclusion requires confirmation of real-robot evaluation, real-world deployment, or sim-to-real transfer verified on a real robot. Do not infer transfer success when the abstract contains no statement that can be read as "verified on a real robot." Record the verification environment in the frontmatter `evidence_setting`, and state explicitly when it is not confirmed.

## Checklist (judge using the title and abstract on the abs page; check the full text if necessary)

- [ ] Is the center of the contribution Physical AI / does it have real-robot evidence?
- [ ] Are the problem, business task, or system targeted specifically identified?
- [ ] Is it not merely an application case (simply applying a method from another topic)?
- [ ] Is there real-robot evaluation, real-world deployment, or sim-to-real transfer verified on a real robot?
- [ ] Can the hardware, environment, and task being evaluated be identified?
- [ ] Is it not complete with simulation-only results? (For sim-to-real claims, check whether real-robot results are present.)
- [ ] Can one robot type (`robot_type`) and one verification environment (`evidence_setting`) be identified?

## Exclusion examples

- Work that does not match the main theme (improvement of a model or method itself is the main purpose, with no contribution to operations/lifecycle)
- Work that merely applies a method to a prediction task in a specific domain, with no contribution as the target theme
- Conferences, journals, corporate blogs, and white papers other than arXiv (out of scope even if open access)
- Simulation-only benchmarks/method proposals without real-robot verification or transfer-to-real-robot verification
- Work targeting only agents in information space and not operating a physical system
- Work whose main contribution is embedding into, or a deployment demonstration for, a specific industry's business processes
- Work consisting only of accuracy improvements to general-purpose models (image, language, etc.) not tied to robots
- Evaluation only in VR/game environments not connected to a real robot
- Papers consisting only of outlook/opinion that do not organize real-robot verification cases

## Example search queries (starting point for Scout)

Combine the following to search arXiv, and run the above checklist on the abs page.
Mechanical collection can also use `scripts/arxiv_search.py` (arXiv API) (see `docs/execution.md`).
The results are candidates; adopt a paper only after verification on the abs page and judgment using the above checklist.

- Core of the topic: combine `all:"physical AI"`, `all:"vision-language-action"`, `all:"robot foundation model"` with real-robot-context modifiers (`real robot`, `hardware`, `field test`, `deployment`, etc.)
- By domain: see the Scout assignment table in `docs/execution.md` for recommended queries by domain

## Handling of verification environments

Verification environments may differ by paper (real-robot evaluation in a laboratory, field deployment, verified sim-to-real transfer, etc.).
In frontmatter and body text, base `evidence_setting` and tags only on what can be confirmed in the abs page/full text, and distinguish simulation results from real-robot results. If not confirmed, state that explicitly.

## About licensing

arXiv publication means "anyone can read it," but redistribution licenses differ by paper.
This repository avoids this problem by not bundling full texts/PDFs and recording only links.
