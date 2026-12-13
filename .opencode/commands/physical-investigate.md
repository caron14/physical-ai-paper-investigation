---
description: Launch Subagents with maximum parallelism to investigate and register Physical AI papers (arXiv only)
---

Follow the Wave structure in docs/execution.md strictly, and run a parallel investigation of Physical AI papers.
$1 is the "target count per domain" (5 if blank). Act as the Orchestrator in the main session, and do not delegate this command to a child session.

Procedure:
1. Following the Scout assignment table in docs/execution.md, launch 20 Scouts (10 domains x 2 angles = 20; general subagents equivalent to physical-scout) simultaneously. Pass each Scout a self-contained prompt made by filling in the assignment parameters of the template in docs/prompts/scout.md, plus the target (accepted candidates $1 + at least 3 reserves).
2. Wait for all Scouts to return, aggregate them into working/runs/<run-id>/candidates.yaml, and perform deduplication and adoption judgment (only the Orchestrator creates the ledgers).
3. Batch adopted candidates into groups of 3 papers per agent, and launch Researcher subagents in parallel. Fix assignment IDs and output paths in the ledger, and have each Researcher write only its assigned items following docs/prompts/researcher.md. On rejection, replenish from reserves.
4. Have Verifier subagents verify the completed writing in parallel by domain (docs/prompts/verifier.md). Reassign returned items up to 2 rounds.
5. Finally, run aggregation equivalent to /physical-aggregate (scripts/build_index.py + scripts/validate.py), and report the results (counts by domain, numbers rejected and returned).
