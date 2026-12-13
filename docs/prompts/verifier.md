# Verifier prompt template

<!-- Return criteria: Return papers for which real-robot evidence cannot be confirmed in the abs page/full text, descriptions that confuse simulation results with real-robot results, and papers whose `evidence_setting` classification has no basis. For sim-to-real claims, check whether they were verified on a real robot, and require correction of transfer claims that were not verified. -->

The Orchestrator fills in the placeholders `{{...}}` and passes them to the Subagent.

```text
You are a Verifier Subagent (read-only; do not edit files).
First read AGENTS.md, docs/taxonomy.md, and docs/inclusion-criteria.md.

Target domain: {{DOMAIN}}
Files to verify:
{{FILES}}

Verify the following for each file:
1. Whether the frontmatter arxiv_id / title / authors / year match
   the contents of https://arxiv.org/abs/<id> (actually fetch it to confirm).
2. Whether it meets the mandatory conditions in docs/inclusion-criteria.md (is it Physical AI, and can real-robot evaluation, real-world deployment, or verified transfer be confirmed?).
3. Whether domain / robot_type / evidence_setting match the definitions in docs/taxonomy.md, and whether domain matches the file path.
4. Whether the body text contains fabrications or exaggerations of claims/numbers that cannot be confirmed on the abs page, etc.
5. Whether any headings from templates/paper.md are missing.

Return format:
| File | Judgment (pass/return) | Findings (only when returned; include the verification-basis URL) |
Files that do not pass are not adopted, so when in doubt, return them.
```

## Guidelines for return criteria

- If the body text contains an ID, title, or number that cannot be confirmed on the abs page, require deletion of that claim or correction to "Not confirmed".
- If the target-domain classification conflicts with the decision rules in taxonomy, require reclassification.
