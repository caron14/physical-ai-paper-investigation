---
description: Regenerate papers/index.yaml and the README paper list from paper files, verify, and report
---

You are in charge of aggregation (Orchestrator). Run the following.

1. Run `python3 scripts/build_index.py` to regenerate papers/index.yaml and the paper list in README.md (between the <!-- PAPER-LIST --> markers). Do not hand-edit.
2. Run `python3 scripts/validate.py` and fix any validation errors.
3. Report the counts by domain and the total, and the validation results.
