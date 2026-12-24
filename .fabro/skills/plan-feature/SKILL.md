---
name: plan-feature
description: Plans a feature or change through a two-phase workflow: (1) inspect the codebase and produce a structured implementation/behavior plan that states chosen assumptions, and (2) translate the plan into inline declarative BDD Gherkin specifications without creating .feature files.
---

# Plan → Inline BDD Specification

## Purpose
Turn a rough idea or requirement into a verified plan and inline Gherkin BDD specifications without interactive questioning. Do **not** create `.feature` files on disk, and do **not** write implementation code or step definitions.

---

## Phase 1: Provide a Plan
When the user introduces a task, feature, or problem:
1. **Inspect Context:** Check existing repository files, schemas, docs, and tests first; let the codebase answer what it already can.
2. **Resolve Ambiguities by Assumption:** Where the requirement is ambiguous, choose the most reasonable interpretation, and record it explicitly in the plan under "Assumptions" so a reviewer can correct it at the approval gate. Do not block or ask the user questions.
3. **Synthesize the Plan:** Present a clear, scannable Markdown plan covering:
   - **Goal & Scope:** What is being built and what is explicitly excluded.
   - **Assumptions:** Every interpretation made in place of asking, stated as one-line decisions.
   - **Business Rules & Decisions:** Every rule, threshold, permission, and state transition the plan commits to.
   - **Core Flows & Edge Cases:** Happy path, validation/error paths, and recovery states.
   - **Affected Components / Touchpoints:** High-level modules, APIs, or workflows impacted (without writing code).

---

## Phase 2: Translate Plan to Inline BDD Specifications
1. **Inline Output Only:** Output the Gherkin specifications directly in your response inside a `gherkin` code block. **Do not create or write `.feature` files to the filesystem.**
2. **1-to-1 Traceability:** Every rule, happy path, and edge case from the Phase 1 plan must map to a tagged scenario (`@AC-01`, `@AC-02`, etc.).
3. **Declarative Gherkin Rules:**
   - Describe *what* the system does in domain language—never *how* (no UI selectors, HTTP status codes, SQL queries, or internal class names).
   - Keep each scenario focused on one action (`Given` context, single `When` action, observable `Then` outcome).
   - Use `Scenario Outline` + `Examples` tables for parameterized rules and boundary conditions.

### Inline BDD Output Template
```gherkin
Feature: <Capability title from plan>
  As a <domain role>
  I want <capability>
  So that <measurable business value>

  Background:
    Given <shared precondition>

  @AC-01
  Scenario: <Happy path behavior>
    Given <initial domain state>
    When <actor performs single business action>
    Then <observable domain outcome>

  @AC-02
  Scenario Outline: <Boundary or failure rule from plan>
    Given <initial state with "<condition>">
    When <actor performs action with "<input>">
    Then <observable outcome "<expected_result">"

    Examples:

      | condition | input | expected_result |
      | valid     | 100   | accepted        |
      | boundary  | 0     | rejected        |
```

## Strict Constraints
- Never ask the user clarifying questions; always proceed with recorded assumptions.
- Never create `.feature` files or any other files on disk beyond the workflow's expected plan artifact.
- Stop after outputting the inline BDD specifications in Phase 2.
