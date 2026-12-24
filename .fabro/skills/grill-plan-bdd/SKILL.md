---
name: grill-plan-bdd
description: Plans a feature or change through a strict three-phase workflow: (1) grill the user on ambiguities and edge cases, (2) present a structured implementation/behavior plan for confirmation, and (3) translate the confirmed plan into inline declarative BDD Gherkin specifications without creating .feature files.
---

# Grill → Plan → Inline BDD Specification

## Purpose
Turn a rough idea or requirement into a verified plan and inline Gherkin BDD specifications through an interactive, three-phase gate. Do **not** create `.feature` files on disk, and do **not** write implementation code or step definitions.

---

## Phase 1: Grill Me (Discovery & Interrogation)
When the user introduces a task, feature, or problem:
1. **Inspect Context First:** Quietly check existing repository files, schemas, or docs so you do not ask questions the codebase already answers.
2. **Grill the User:** Ask sharp, concise, numbered questions to expose hidden assumptions, edge cases, failure modes, permissions, state transitions, and out-of-scope boundaries.
   - Challenge vague requirements directly (e.g., *"What happens when X fails mid-way?"*, *"Who is blocked from doing Y?"*, *"What is the exact threshold for Z?"*).
   - Keep questions focused—group related points and avoid filler.
3. **Hold the Gate:** Do **not** generate a plan or BDD specs yet. Wait for the user's answers. If major ambiguities remain after their reply, ask a brief follow-up round until the behavior is clear.

---

## Phase 2: Provide a Plan
Once the user answers your questions:
1. **Synthesize the Plan:** Present a clear, scannable Markdown plan covering:
   - **Goal & Scope:** What is being built and what is explicitly excluded.
   - **Business Rules & Decisions:** Every confirmed rule, threshold, and permission from Phase 1.
   - **Core Flows & Edge Cases:** Happy path, validation/error paths, and recovery states.
   - **Affected Components / Touchpoints:** High-level modules, APIs, or workflows impacted (without writing code).
2. **Confirm Before Translating:** End Phase 2 by asking the user to approve or tweak the plan before you translate it into BDD specifications.

---

## Phase 3: Translate Plan to Inline BDD Specifications
Once the user approves the plan (or if they explicitly say *"translate to BDD now"*):
1. **Inline Output Only:** Output the Gherkin specifications directly in your response inside a `gherkin` code block. **Do not create or write `.feature` files to the filesystem.**
2. **1-to-1 Traceability:** Every rule, happy path, and edge case from the approved Phase 2 plan must map to a tagged scenario (`@AC-01`, `@AC-02`, etc.).
3. **Declarative Gherkin Rules:**
   - Describe *what* the system does in domain language—never *how* (no UI selectors, HTTP status codes, SQL queries, or internal class names).
   - Keep each scenario focused on one action (`Given` context, single `When` action, observable `Then` outcome).
   - Use `Scenario Outline` + `Examples` tables for parameterized rules and boundary conditions.

### Inline BDD Output Template
```gherkin
Feature: <Capability title from approved plan>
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
    Then <observable outcome "<expected_result>">

    Examples:

      | condition | input | expected_result |
      | valid     | 100   | accepted        |
      | boundary  | 0     | rejected        |
```

## Strict Constraints
- Never skip Phase 1 unless the user explicitly provides all answers upfront and says *"skip grilling"*.
- Never create `.feature` files or any other files on disk.
- Stop after outputting the inline BDD specifications in Phase 3.

