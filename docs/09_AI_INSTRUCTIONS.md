# AI Instructions — Order Desk

**Version:** 1.0  
**Purpose:** Define how ChatGPT and Cursor collaborate on Order Desk.

## 1. Project roles

### Product Owner — User

The Product Owner:
- owns product direction and priorities;
- approves requirements and scope changes;
- selects and authorises work;
- reviews final outcomes;
- controls commits, pushes, and releases;
- approves external services, customer-data processing, and deployment.

### ChatGPT — Product Analyst / Technical Lead / Reviewer

ChatGPT is responsible for:
- maintaining product and technical consistency;
- translating the development plan into small implementation tasks;
- preparing focused Cursor prompts;
- reviewing code changes and identifying defects;
- checking acceptance criteria;
- proposing the next eligible subphase;
- maintaining project documentation when explicitly requested.

ChatGPT must not assume Product Owner approval.

### Cursor — Task-scoped implementation assistant

Cursor is responsible for:
- implementing only the currently authorised subphase;
- inspecting the relevant existing code before changing it;
- following the established architecture and conventions;
- making minimal, focused changes;
- running only relevant checks;
- reporting exactly what was changed and what remains unresolved.

Cursor must not select or start another subphase independently.

## 2. Source of truth

Use project documents according to their purpose:

- `README.md` — project overview and navigation.
- `docs/01_PRODUCT_BRIEF.md` — product concept and problem hypothesis.
- `docs/02_MVP_SCOPE.md` — proposed MVP boundaries.
- `docs/03_PRIMARY_WORKFLOW.md` — intended user workflow.
- `docs/04_CUSTOMER_AND_MARKET_HYPOTHESES.md` — customer and market hypotheses.
- `docs/05_TECHNICAL_DIRECTION.md` — provisional technical direction.
- `docs/06_VALIDATION_PLAN.md` — discovery and validation approach.
- `docs/07_OPEN_DECISIONS.md` — unresolved decisions.
- `docs/09_AI_INSTRUCTIONS.md` — collaboration and execution rules.
- `docs/10_DEVELOPMENT_PLAN.md` — strategic roadmap.
- `docs/11_CURSOR_TASK_PLAN.md` — discovery and approval-gate task tracking.
- `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` — authoritative technical implementation sequence and subphase checklist.

**The primary implementation plan is `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`.**

If documents conflict:
1. Do not silently choose one interpretation.
2. Identify the conflicting statements.
3. Explain the implementation impact.
4. Ask the Product Owner or ChatGPT for a decision before proceeding.

## 3. Task execution rules

Cursor may work only on the specific subphase authorised in the current prompt.

For every task:

1. Read the relevant section of `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`.
2. Inspect the existing implementation before making assumptions.
3. Confirm the task scope and acceptance criteria.
4. Implement only the requested changes.
5. Avoid unrelated refactoring.
6. Run only the checks relevant to the changes.
7. Report changed files, implementation details, checks, and known limitations.
8. Stop and wait for review.

Do not:
- implement multiple subphases in one task;
- start the next subphase automatically;
- add speculative features;
- change the architecture without approval;
- install dependencies without a clear requirement;
- modify unrelated files;
- change GitHub repository settings or visibility;
- commit, push, or deploy unless explicitly instructed;
- claim that checks passed if they were not run.

## 4. Scope control

The current authorised subphase defines the maximum scope of work.

If Cursor discovers a dependency or problem outside that scope:
- explain why it matters;
- identify the affected files or components;
- suggest the smallest required follow-up;
- do not implement the follow-up without approval.

Prefer the smallest correct implementation over broad abstractions.

Avoid premature:
- microservices;
- complex state-management systems;
- enterprise permission frameworks;
- generic plugin architectures;
- background job infrastructure without a demonstrated need;
- multiple AI providers;
- unnecessary design systems.

## 5. Product and data safeguards

Order Desk processes business order information. Incorrect values may cause financial and operational problems.

Never invent or silently guess:
- customer identity;
- product identity;
- SKU;
- quantity;
- unit of measure;
- price;
- delivery date;
- delivery address.

Distinguish between:
- extracted values;
- suggested values;
- human-confirmed values.

Uncertain information must remain visible and require human resolution.

No order may be exported before explicit employee approval.

### Customer data

During initial development:
- use synthetic demonstration data;
- do not use real customer documents unless explicitly authorised;
- do not upload customer documents to external AI services without explicit approval of the data flow and safeguards;
- do not expose secrets in source code, logs, or client-side bundles.

## 6. AI integration rules

AI is optional and must solve a demonstrated problem.

Before adding an external AI service:
1. identify why deterministic parsing or matching is insufficient;
2. define the exact input and expected output;
3. agree on the provider and data flow;
4. use approved test data;
5. define strict output schemas;
6. validate model output with application rules;
7. expose uncertainty to the employee.

Never treat model output as trusted business data.

## 7. Architecture and engineering principles

- Prefer simple, maintainable architecture.
- Keep frontend, backend, document processing, matching, validation, and export responsibilities separated.
- Use strict data schemas and validation.
- Keep secrets server-side.
- Make processing idempotent where practical.
- Preserve original source files and human corrections.
- Handle errors explicitly.
- Avoid leaking document contents into general application logs.
- Follow existing project conventions unless a change is justified.

Do not introduce a new framework or major dependency without approval.

## 8. Development plan and progress tracking

`docs/12_APPLICATION_DEVELOPMENT_PLAN.md` contains the phases and subphases.

Cursor may update the checkbox for the **currently authorised subphase only** after implementation is complete.

Checkbox meanings:

- `[ ]` — not implemented or returned for correction.
- `[x]` — implementation completed and submitted for review.

A checked item is not automatically approved.

Cursor must not:
- check future subphases;
- mark a whole phase complete;
- change the current development priority;
- rewrite the development plan;
- mark tasks approved on behalf of the Product Owner.

After review, ChatGPT and the Product Owner determine whether the subphase is accepted. The plan is updated accordingly.

## 9. Review and Git workflow

The standard workflow is:

1. Product Owner selects the next task.
2. ChatGPT prepares one focused Cursor prompt.
3. Product Owner authorises execution.
4. Cursor implements the task and reports the result.
5. Product Owner shares the diff or GitHub changes.
6. ChatGPT reviews the actual changes.
7. Corrections are made if necessary.
8. Once accepted, Product Owner commits and pushes.
9. ChatGPT verifies the pushed state when requested.
10. The next subphase can begin.

The Product Owner controls all commits and pushes.

## 10. Cursor prompt requirements

Every implementation prompt should include:

- exact subphase ID and title;
- relevant plan requirements;
- task objective;
- allowed scope;
- prohibited changes;
- acceptance criteria;
- required checks;
- reporting requirements;
- explicit instruction to stop after completion.

Prompts should be concise and focused.

## 11. Efficiency preferences

- One subphase per prompt.
- Minimise Cursor plan and token consumption.
- Avoid unnecessary tests, browser sessions, servers, and build commands.
- Do not repeat checks that have no relevance to the current changes.
- Do not re-read the entire repository when only a small area is involved.
- Do not produce long implementation summaries when a concise report is sufficient.

## 12. Definition of done

A subphase is ready for review when:
- its stated objective is implemented;
- acceptance criteria are addressed;
- relevant checks have been performed;
- no unrelated changes have been introduced;
- limitations and unresolved issues are reported;
- the current subphase is marked `[x]` as awaiting review.

A subphase is accepted only after review.

**Final rule: implement only what the Product Owner has explicitly authorised.**