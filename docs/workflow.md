# Paper addition workflow (procedure for a single run)

For parallel runs, `docs/execution.md` prevails. This file describes the procedure for adding a single paper.

1. Check the mandatory conditions and checklist in `docs/inclusion-criteria.md`.
2. Fetch the arXiv abs page and confirm `arxiv_id` / title / authors / year / version.
3. Check for duplicate `arxiv_id` in `papers/index.yaml` and under `papers/`.
4. Follow the decision rules in `docs/taxonomy.md` to choose one primary domain (for the additional mandatory fields `robot_type` and `evidence_setting`, choose one each from the classifications).
5. Copy `templates/paper.md` to create `papers/<domain>/<arxiv-id>-<slug>.md`, and fill in the frontmatter and body text.
   Write the verification environment (real-robot laboratory / field / sim-to-real transfer) only when confirmed.
6. Run `python3 scripts/build_index.py` to regenerate `papers/index.yaml` and the README paper list.
7. Run `python3 scripts/validate.py` to verify duplicates, required fields, and link consistency.
