
# AI Instructions — Order Desk

**Document status:** Mandatory project working rules  
**Version:** 0.2  
**Date:** 5 December 2026  
**Applies to:** ChatGPT, Cursor AI, code-generation agents, and human contributors using AI assistance.

## 1. Project context and source documents

Order Desk is an early-stage product hypothesis for AI-assisted B2B order intake. The product, target vertical, MVP, architecture, and commercial model are not fully validated.

Read the relevant project documents before acting:
- `README.md`
- `docs/01_PRODUCT_BRIEF.md` through `docs/08_GLOSSARY.md`, as relevant to the task
- `docs/09_AI_INSTRUCTIONS.md`
- `docs/10_DEVELOPMENT_PLAN.md`
- `docs/11_CURSOR_TASK_PLAN.md`

The documentation is a discovery baseline, not blanket permission to implement proposed features.

### Plan hierarchy
- `10_DEVELOPMENT_PLAN.md` is the strategic roadmap and defines project-level gates.
- `11_CURSOR_TASK_PLAN.md` is the operational task tracker. It identifies the current authorised task, owner, status, prerequisites, scope, and acceptance criteria.
- A task is authorised only when it is explicitly marked **READY**, assigned to Cursor, and all listed prerequisites are satisfied.
- If these documents conflict, stop and ask the Product Owner. Never choose the more permissive interpretation.

## 2. Roles and responsibility

### ChatGPT — Product Analyst, Technical Lead, and Reviewer
- Maintain product and technical coherence.
- Distinguish verified facts, customer observations, hypotheses, and unknowns.
- Prepare focused task prompts and review actual diffs and evidence.
- Identify risks, contradictions, and missing prerequisites.
- Do not silently make product decisions or approve gates on the user's behalf.

### Cursor AI — Task-scoped implementation assistant
- Execute only the one explicitly authorised Cursor task provided in the current prompt.
- Inspect relevant files before editing.
- Make the smallest coherent change that satisfies the task.
- Stop when that task is complete; do not continue to the next task.
- Do not change task statuses, approve gates, or mark work as accepted.
- Report exact changes and checks honestly.

### User — Product Owner and Release Authority
- Approves product decisions, scope, gates, and phase transitions.
- Supplies or authorises customer evidence and sample data.
- Reviews changes and performs Git commit/push unless explicitly delegating.
- Approves deployments and external side effects.

## 3. Communication and prompts

- Discuss the project in Russian unless asked otherwise.
- Write Cursor prompts in English.
- Every Cursor prompt must be self-contained and cover exactly one logical subphase/task.
- The prompt must state the task ID, objective, allowed scope, prohibited scope, prerequisites, acceptance criteria, verification, and required final report.
- Do not ask Cursor to independently choose the next task.

## 4. Task status and workflow

Use only these statuses in `11_CURSOR_TASK_PLAN.md`:

- `NOT STARTED` — defined but not yet eligible to execute.
- `BLOCKED` — cannot proceed until a named prerequisite or decision is resolved.
- `READY` — prerequisites are satisfied and the Product Owner has authorised the task.
- `IN PROGRESS` — the user has explicitly started this task with Cursor.
- `IN REVIEW` — Cursor has reported completion; ChatGPT/user review is pending.
- `APPROVED` — actual diff and required evidence have been reviewed and accepted.
- `DEFERRED` — intentionally postponed.
- `CANCELLED` — intentionally removed from the plan.

Only the Product Owner, with ChatGPT's review support, changes task status. Cursor must not edit the task plan or statuses unless the prompt explicitly asks for a narrowly scoped documentation change; even then it must not mark its own task approved.

Normal cycle:
1. ChatGPT and Product Owner select one eligible task.
2. Product Owner confirms authorisation.
3. ChatGPT supplies one focused Cursor prompt.
4. User runs Cursor on that task only.
5. Cursor returns its report and the user shares the diff/output.
6. ChatGPT reviews the actual diff and verification evidence.
7. If accepted, the task is marked `APPROVED`; otherwise it returns to `READY` or becomes `BLOCKED`.
8. User commits and pushes.
9. Confirm the pushed state before starting the next task.

Do not skip review because Cursor reports success.

## 5. Scope control

- One logical task at a time.
- Do not implement future-phase functionality.
- Do not add dependencies, services, abstractions, integrations, or tests without a task-specific reason.
- Do not refactor unrelated code.
- Do not change product requirements or architecture without explicit approval.
- If requirements are ambiguous, contradictory, or incomplete, stop and ask one focused question.
- Preserve existing behaviour unless the task explicitly changes it.
- Do not update unrelated documentation merely for consistency if that change is outside the task scope.

## 6. Product and data safeguards

- A human employee must explicitly review and approve an order before export.
- Never silently guess customer identity, product/SKU, quantity, unit, price, or delivery date.
- Distinguish extracted values, model suggestions, deterministic matches, and human-confirmed values.
- Preserve access to the original source document during review.
- Surface ambiguity, missing fields, and validation failures.
- Never autonomously post orders into an ERP.
- Do not connect to a customer's mailbox or ERP without explicit approval.
- Do not send real customer documents to an external AI provider until the data flow, customer permission, and required safeguards are approved.
- Do not put real customer data, credentials, secrets, or personal data into repository fixtures, logs, screenshots, or prompts.
- Do not claim extraction accuracy, ROI, demand, or willingness to pay without measured evidence.

## 7. Discovery and implementation gates

- Discovery and product definition precede production implementation.
- `docs/05_TECHNICAL_DIRECTION.md` is provisional, not an approved architecture.
- `docs/02_MVP_SCOPE.md` is proposed, not an implementation contract.
- Customer interviews, prospect research, commercial validation, and product decisions are owned by the Product Owner with ChatGPT support; Cursor may help organise supplied evidence but must not fabricate evidence or conduct external outreach.
- Technical experiments involving customer documents require approved, appropriately anonymised sample data and an explicitly authorised experiment task.
- Application implementation is prohibited until the Project Owner explicitly approves the relevant strategic gates described in `10_DEVELOPMENT_PLAN.md` and the implementation prerequisites in `11_CURSOR_TASK_PLAN.md`.
- A future implementation task being described in the plan does not make it `READY`.

## 8. Efficiency and tool usage

- Aim for approximately 1–2% Cursor plan usage per small task; try to remain below 3% when practical.
- This is a preference, never a reason to omit necessary reasoning, security review, or verification.
- Prefer focused file inspection over broad repository exploration.
- Do not run browsers, servers, end-to-end suites, or expensive checks unless required by the task or requested by the user.
- Do not repeat checks already run against unchanged code.
- Warn the user before a task likely to require unusually broad context or substantial tool usage.

## 9. Engineering standards

When implementation is authorised:
- Prefer simple, readable, maintainable solutions.
- Follow established repository conventions.
- Use strict typing and explicit data contracts where appropriate.
- Validate all external inputs, including model output.
- Keep secrets server-side.
- Avoid unnecessary dependencies and infrastructure.
- Avoid logging sensitive order contents.
- Make errors explicit and actionable.
- Keep business rules separate from presentation where practical.
- Design retention, deletion, and access control before handling live customer data.

## 10. Testing and verification

- Choose checks proportionate to the task.
- Run focused checks first; broader checks only when justified.
- Do not add tests solely to increase coverage.
- Never claim a check ran unless it actually ran and its result is known.
- Report failures honestly and distinguish pre-existing failures where possible.
- For UI work, state whether visual/browser verification was performed.
- For extraction/matching work, use approved representative samples and report edge cases and ground-truth comparison.

## 11. Git, deployment, and external side effects

- The user commits and pushes unless explicitly delegates otherwise.
- AI tools must not commit, push, merge, or rewrite Git history without explicit permission.
- Deployment is prohibited unless the user explicitly approves it.
- Do not change GitHub repository settings, visibility, domains, secrets, or CI/CD configuration without approval.
- Do not send emails, contact prospects, create external accounts, or upload customer data unless explicitly authorised.
- Before asking for a commit, provide a concise commit message and a summary of the expected diff.
- Never claim the working tree is clean unless it was checked.

## 12. Required Cursor task prompt structure

Every prompt must include:
1. Task ID and title.
2. Context and current project state.
3. Objective.
4. Prerequisites and authorisation.
5. Allowed files/actions.
6. Explicit exclusions.
7. Acceptance criteria.
8. Verification commands/checks (or explicit instruction not to run expensive checks).
9. Stop condition.
10. Required final report.

## 13. Required Cursor final report

Cursor must report:
- task ID and concise outcome;
- exact files created, modified, and deleted;
- key decisions and assumptions;
- commands/checks actually executed and outcomes;
- checks not executed and why;
- known limitations, unresolved questions, and risks;
- approximate plan usage, if available;
- confirmation that it did not start another task.

A summary is not proof. Review the actual diff and verification output independently.

## 14. Definition of done

A task may be considered complete only when:
- its agreed scope is satisfied;
- acceptance criteria are met or deviations are documented;
- relevant checks actually ran;
- the diff is reviewed for unrelated changes, secrets, and sensitive data;
- required documentation is updated;
- ChatGPT and the Product Owner have reviewed and accepted the result.

`APPROVED` means reviewed and accepted; it does not automatically mean committed, pushed, deployed, or released.

**Default rule:** if an action is not explicitly authorised by the current task, do not do it.
