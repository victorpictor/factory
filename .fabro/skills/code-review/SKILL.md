---
name: review-simplify-clean
description: Performs a final pre-merge code review and simplification pass on git diffs to eliminate over-engineering, enforce KISS and Uncle Bob's Clean Code rules, verify 100% BDD scenario coverage, and confirm all tests pass before opening a GitLab Merge Request.
---

# Final Code Review & Simplification Gate

## Purpose
Act as a strict, skeptical code reviewer before a GitLab Merge Request is created. Audit the branch diff (`git diff main...HEAD` or staged/uncommitted changes against the target branch), strip out any speculative complexity or Clean Code violations, verify every `@AC-XX` BDD scenario is covered, and confirm the test suite is green.

---

## Phase 1: Diff & Spec Audit
1. **Inspect Full Branch Diff:** Run `git diff` against the base branch to examine every added or modified line in both production and test files.
2. **Verify BDD Traceability:** Cross-check every `@AC-XX` tag from the approved BDD specification against the added tests. Flag any missing scenario, untested edge case, or behavior built without a corresponding spec.

---

## Phase 2: Over-Engineering & KISS Audit
Ruthlessly cut unnecessary complexity introduced during implementation:
1. **Dead & Speculative Code (YAGNI):** Delete unused helpers, unreferenced parameters, dead branches, commented-out code, and configuration flags not required by the BDD scenarios.
2. **Premature Abstractions:** Flatten single-implementation interfaces, pass-through wrapper classes, unnecessary factories, and multi-layer indirection back into direct, straightforward functions.
3. **Control Flow Simplification:** Replace deep nesting (`if/else` ladders) with guard clauses and early returns; replace clever or dense one-liners with clear, readable statements.

---

## Phase 3: Uncle Bob's Clean Code Gate
Inspect every changed function and module against these hard rules and refactor immediately if violated:
1. **Function Size & Abstraction:** Split any function doing more than one thing or mixing high-level orchestration with low-level details.
2. **Intention-Revealing Names:** Rename vague identifiers (`data`, `result`, `item`, `temp`, `handle`, `process`) to exact domain terms from the BDD spec; extract magic literals into named constants.
3. **Command-Query Separation (CQS):** Separate functions that mutate state from functions that compute and return values.
4. **Argument Count:** Reduce functions with 3+ parameters by decomposing responsibilities or introducing a cohesive domain object where appropriate.
5. **Comment Hygiene:** Delete comments that merely narrate *what* the code does; express intent through function and variable names instead.
6. **Clean Tests (F.I.R.S.T.):** Ensure tests contain no duplicated setup noise, sleep/timing hacks, or assertions on private internals.

---

## Phase 4: Final Verification Gate
1. **Run Full Verification:** Execute the repository's full test suite, linter, and type checker.
2. **Gate Verdict:**
   - If any test fails or a Clean Code / KISS violation remains unfixed, **fix it and re-run** before finishing.
   - Only pass the gate once the diff is minimal, clean, and 100% green.

---

## Output Summary
Provide a concise pre-MR review report:
- **Simplifications Made:** Specific abstractions, dead code, or complex blocks removed.
- **Clean Code Fixes:** Naming, function-splitting, or CQS improvements applied.
- **BDD Coverage Check:** Confirmation that all `@AC-XX` scenarios map to passing tests.
- **Gate Status:** `PASS — Ready for GitLab MR` (with test suite verification).

