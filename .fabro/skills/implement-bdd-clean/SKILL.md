---
name: implement-bdd-clean
description: Implements inline BDD Gherkin specifications using strict test-first development (TDD/BDD), KISS (Keep It Simple), and Robert C. Martin's Clean Code principles.
---

# Implement BDD Specification (Test-First, KISS, Clean Code)

## Purpose
Take the inline BDD Gherkin specifications from the planning phase and deliver working, well-tested production code by writing failing tests first, writing the simplest code to pass them, and refactoring to Clean Code standards.

---

## Phase 1: Inspect & Align with Project Conventions
Before writing any files:
1. **Detect Test Stack & Layout:** Inspect existing tests, configuration files, and directory structure to match the repository's native test framework (e.g., `pytest`, `pytest-bdd`, `behave`, `jest`, `vitest`, `playwright`, `junit`) and naming conventions.
2. **Map Every Scenario:** List every `@AC-XX` scenario and `Scenario Outline` row from the provided BDD specification so zero acceptance criteria are missed.
3. **Avoid Unnecessary Abstractions:** Check existing helpers and domain modules so you reuse what exists instead of inventing new layers.

---

## Phase 2: Write Tests First (Red Phase)
Translate the inline BDD specifications directly into executable automated tests **before writing any production code**:
1. **1-to-1 Scenario Coverage:** Every `@AC-XX` scenario and `Examples` table row must have a corresponding test case or parameterized test entry.
2. **Preserve BDD Structure:** Organize each test clearly into **Arrange (`Given`)**, **Act (`When`)**, and **Assert (`Then`)** blocks, keeping the test name aligned with the scenario title and tag (e.g., `test_ac01_...`).
3. **Test Observable Behavior Only:** Assert on public interfaces, return values, state changes, or domain events—never internal private methods or implementation details.
4. **Verify Failure First:** Run the test suite and confirm the new tests fail for the right reason (missing behavior, not syntax/import errors) before touching production code.

---

## Phase 3: Keep It Simple — Minimal Implementation (Green Phase)
Write the simplest possible production code that makes all tests pass:
1. **KISS & YAGNI:** Solve only what the BDD scenarios specify. Do **not** add speculative features, unused config flags, premature interfaces, or generic frameworks for single use cases.
2. **Direct & Readable Logic:** Favor straightforward control flow, early returns (guard clauses), and standard library constructs over clever one-liners or deep inheritance hierarchies.
3. **Verify Green:** Run the full test suite and confirm every new and existing test passes.

---

## Phase 4: Refactor to Uncle Bob's Clean Code Standards
With green tests acting as a safety net, refactor both production and test code against Robert C. Martin's Clean Code principles:
1. **Meaningful Names:** Use intention-revealing, pronounceable domain names from the BDD specification; eliminate vague names (`data`, `info`, `manager`, `handle`, `temp`) and magic numbers/strings.
2. **Small, Focused Functions:** Keep functions short (ideally under 20 lines) with a single level of abstraction per function.
3. **Single Responsibility Principle (SRP):** Ensure each function, class, and module has one clear reason to change.
4. **Command-Query Separation (CQS):** Functions should either mutate state (Command) or return data (Query), never both.
5. **Minimal Arguments:** Keep function parameters to 0–2 where possible; group cohesive parameters into a domain value object only when clarity improves.
6. **Self-Documenting Code:** Remove redundant or commented-out code; rely on expressive naming and structure rather than explanatory comments (reserve comments strictly for non-obvious *why* decisions).
7. **Clean Tests (F.I.R.S.T.):** Keep tests Fast, Independent, Repeatable, Self-validating, and Timely, with one logical assertion concept per test.
8. **Final Verification:** Re-run the entire test suite and any configured linters/type-checkers to confirm everything remains green.

---

## Output Summary
When finished, provide a concise summary listing:
- **Tests Added:** Mapping each `@AC-XX` tag to its test file and test function.
- **Production Files Changed:** Brief explanation of the simple design choices made.
- **Verification:** Confirmation that all tests pass.

