# Level 3: Architecture Rework (150 XP)

## Steps
1. Pick **one** target below.
2. Write `submission/DESIGN.md` (1 page): current problems, target design, migration plan, rollback. Get it approved by an evaluator **before** you write code.
3. Implement behind the same public contract. `python -m pytest tests/contract -q` must stay green.
4. Add tests for the new structure. Update the docs.

## Targets
- **A. Leads module.** `leads.py` mixes routing concerns, rules and storage, and one collection holds two document kinds. Separate a service layer from a repository, and make "kind" and "soft-deleted" impossible to forget (the cause of bugs 3 and 4).
- **B. Gateway.** Replace the route table plus the separate `PUBLIC_ROUTES` set with one table where each route **declares** its auth policy, and where headers are forwarded by one function. Make bugs 5 and 10 impossible by design.
- **C. Usage and sessions.** One aggregation path for token usage, and a session counter that is safe under threads and replaceable by a shared store.

## Limits
- CPU and memory: the full test run must finish in a few seconds on a 4-core, 8 GB laptop.
- No new heavy dependencies (the standard library plus `pytest`).
- The paths, methods, status codes and response shapes in `tests/contract/` do not change.

## How it is scored (150 XP)
Design doc 40 · contract and new tests 40 · diff clarity and docs 40 · rollback and honesty about trade-offs 30.
