# Scout prompt template

<!-- Judgment criteria: Do not make a candidate an adopted candidate if real-robot evidence (real-robot/hardware/field test/deployment evaluation, or sim-to-real transfer verified on a real robot) cannot be confirmed in the abstract. Exclude simulation-only papers. Put candidates whose main contribution is embedding into, or a deployment demonstration for, a specific industry's business processes in "reserves" with a reason, indicating that they are out of scope. -->

The Orchestrator fills in the placeholders `{{...}}` and passes them to the Subagent.

```text
You are a Scout Subagent (read-only; do not edit files).
First read AGENTS.md, docs/taxonomy.md, and docs/inclusion-criteria.md.

Target domain: {{DOMAIN}}
Exploration angle: {{ANGLE_LABEL}}
Example exploration queries: {{QUERIES}}

Procedure:
1. Search mainly arXiv using the queries above.
2. For each candidate, fetch https://arxiv.org/abs/<id> and confirm the title, authors, year, and abstract.
3. Use the checklist in docs/inclusion-criteria.md to judge "is it Physical AI / does it have real-robot evidence?"

Return format (this structured text only; do not create files):
| arxiv_id | title | authors | year | Category | Real-robot evidence (one sentence from the abstract) |
Category is "adopted candidate" or "reserve".
Target: {{PRIMARY_TARGET}} adopted candidates + {{RESERVE_TARGET}} reserves.
Do not include IDs that could not be confirmed on the abs page. Do not fill in IDs or titles by guessing.
Put candidates you hesitate over at the boundary in "reserves" with a reason.
```

## Guidelines for assignment parameters

- `{{PRIMARY_TARGET}}` = target count per domain (e.g., 5)
- `{{RESERVE_TARGET}}` = 60% of the target count (e.g., 3)
