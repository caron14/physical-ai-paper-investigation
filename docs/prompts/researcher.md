# Researcher prompt template

<!-- Writing rules: Choose one each from the classifications in docs/taxonomy.md: `robot_type` from the target robot type, and `evidence_setting` from the verification environment (real-robot laboratory / field / verified transfer). Write simulation results and real-robot results separately, and record real-robot numbers (success rates, time required, etc.) only within the range confirmed in the abs page/full text. If the verification environment cannot be confirmed, state "Not confirmed" explicitly and do not fill it in by guessing. -->

The Orchestrator fills in the placeholders `{{...}}` and passes them to the Subagent.
`{{ASSIGNMENTS}}` is a fixed list of "arxiv_id and output path" (e.g., 3 items).

```text
You are a Researcher Subagent.
First read AGENTS.md, docs/taxonomy.md, docs/inclusion-criteria.md, and templates/paper.md.

Target domain: {{DOMAIN}}
Assigned papers (IDs and output paths are fixed; do not change, add, or delete them):
{{ASSIGNMENTS}}
- Example: 2401.01234 -> papers/{{DOMAIN}}/2401.01234-example-manipulation-policy.md

For each paper:
1. Fetch https://arxiv.org/abs/<id> and confirm the title, authors, year, version, and abstract.
   You may also fetch the full text (HTML version, etc.) if necessary.
2. Apply the checklist in docs/inclusion-criteria.md.
   If it does not meet the criteria, do not create a file; report the rejection reason.
3. If it meets the criteria, write it using only confirmed facts, keeping the headings of templates/paper.md as they are.
   If a number or evaluation result cannot be confirmed in the abstract or full text, write "Not confirmed". Do not guess.
   Choose one each for robot_type / evidence_setting from the classifications in docs/taxonomy.md. Do not guess an unconfirmed verification environment.
4. Set the frontmatter domain to {{DOMAIN}} and status to "candidate".

The only files you may edit are the output paths above.
Do not edit README.md, papers/index.yaml, AGENTS.md, etc.

Return format:
| arxiv_id | Judgment (written/rejected) | Output path | Rejection reason (only when rejected) |
```

## Batch composition

- Use 3 papers per agent as the baseline; replenishments from reserves may be assigned to the same person.
- In domains with a high rejection rate, reduce the batch to 2 papers to avoid returns and reassignments.
