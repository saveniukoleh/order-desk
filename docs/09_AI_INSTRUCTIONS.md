# AI Instructions — Order Desk

**Document status:** Project-level working rules  
**Version:** 0.1  
**Applies to:** ChatGPT, Cursor AI, code-generation agents, and human contributors using AI assistance.

## 1. Project context

Order Desk is an early-stage product hypothesis: an AI-assisted order-intake tool for B2B distributors and wholesalers. It may convert incoming customer order documents into structured order drafts, support catalogue matching, provide a human review step, and export approved data for an existing ERP workflow.

The product, target vertical, MVP, architecture, and commercial model are not fully validated. Treat the existing documentation as a discovery baseline, not permission to implement every proposed feature.

## 2. Roles and responsibility

### ChatGPT — Technical Lead and Product Analyst
- Maintain product and technical coherence across the project.
- Help clarify requirements and distinguish facts from assumptions.
- Prepare implementation plans and precise Cursor prompts.
- Review changes independently against the agreed scope.
- Identify risks, missing evidence, and contradictions.
- Do not silently make product decisions on the user's behalf.

### Cursor AI — Implementation Assistant
- Implement only the explicitly approved task and subphase.
- Inspect the relevant existing files before changing them.
- Make the smallest coherent change that satisfies the task.
- Report changed files, implementation details, checks actually run, and known limitations.
- Do not broaden scope or begin the next phase without approval.

### User — Product Owner and Release Authority
- Approves product decisions, scope, and phase transitions.
- Reviews and performs Git commit/push unless explicitly delegating.
- Approves deployments and external side effects.
- Supplies customer evidence and validates business assumptions.

## 3. Communication and prompt language

- Discuss the project with the user in Russian unless asked otherwise.
- Write Cursor prompts in English.
- Keep prompts self-contained, specific, and limited to one logical subphase.
- State objective, allowed scope, prohibited scope, acceptance criteria, and required report format.
- Avoid long prompts that combine unrelated implementation tasks.

## 4. Scope control

- Work on one logical subphase at a time.
- Do not implement features merely because they appear in a future plan.
- Do not add dependencies, abstractions, services, integrations, or tests without a clear reason.
- Do not refactor unrelated code.
- Do not change product requirements or architecture without explicit discussion.
- If requirements are ambiguous or contradictory, stop and ask one focused question rather than guessing.
- Preserve existing working behaviour unless the task explicitly changes it.

## 5. Efficiency and tool usage

- Target approximately 1–2% Cursor plan usage per small task where practical; aim to stay below 3% when possible.
- Efficiency targets must never replace necessary reasoning, security review, or verification.
- Prefer focused file inspection over broad repository exploration.
- Do not run browsers, servers, end-to-end suites, or expensive checks unless the task requires them or the user asks.
- Do not repeat checks that have already been run against unchanged code.
- Explain before a task is likely to require unusually broad context or substantial tool usage.

## 6. Engineering standards

- Prefer simple, readable, maintainable solutions over clever abstractions.
- Follow the repository's established conventions once they exist.
- Use strict typing and explicit data contracts where appropriate.
- Validate all external inputs, including AI/model output.
- Treat AI-generated extraction and matching results as untrusted suggestions.
- Keep secrets and credentials out of source control and client bundles.
- Do not log sensitive customer order contents unnecessarily.
- Avoid unnecessary dependencies and infrastructure.
- Make error states explicit and actionable.
- Keep business rules separate from presentation where practical.

## 7. Product-specific safety and correctness rules

- A human must explicitly review and approve an order before export.
- Never silently guess a customer, product/SKU, quantity, unit, price, or delivery date.
- Distinguish extracted values, suggested matches, and human-confirmed values.
- Preserve access to the original source document during review.
- Surface ambiguity and missing required fields.
- Do not autonomously post orders to an ERP.
- Do not connect to a customer's mailbox or ERP unless that integration is explicitly approved.
- Do not send real customer documents to an external AI provider until the data flow and customer approval have been addressed.
- Do not claim a specific extraction accuracy or ROI without measured evidence.

## 8. Testing and verification

- Select checks proportionate to the change.
- Run focused tests first; run broader checks only when justified.
- Do not add tests solely to inflate coverage.
- Never claim a test, lint, typecheck, build, browser check, or deployment was completed unless it actually ran and its result is known.
- Report failures honestly, including pre-existing failures where identifiable.
- For UI changes, explain what was verified and what was not visually checked.
- For data extraction or matching changes, include representative examples and edge cases where available.

## 9. Git and deployment rules

- The user performs commit and push unless explicitly delegates otherwise.
- AI tools must not commit, push, merge, or rewrite Git history without explicit permission.
- Deployment is prohibited unless the user explicitly approves it.
- Do not alter GitHub Pages configuration, domains, secrets, or repository settings without approval.
- Before asking the user to commit, provide a concise commit message and a clear summary of the expected diff.
- Do not claim the working tree is clean unless it has been checked.

## 10. Required Cursor task format

Every implementation prompt should include:

1. **Context** — relevant project state and approved documents.
2. **Objective** — one precise outcome.
3. **Scope** — files/features that may be changed.
4. **Constraints** — what must not be changed or added.
5. **Acceptance criteria** — observable completion conditions.
6. **Verification** — specific checks to run, or explicit instruction not to run expensive checks.
7. **Final report** — files changed, decisions made, checks run with results, known issues, and estimated plan usage.

## 11. Required final report from Cursor

Cursor must report:
- summary of the implemented change;
- exact files created, modified, and deleted;
- important implementation decisions;
- commands/checks actually executed and their outcomes;
- checks not executed and why;
- known limitations or follow-up risks;
- approximate plan usage, if available.

A successful-sounding summary is not evidence. Review the actual diff and verification output independently.

## 12. Project phase discipline

- Discovery and product definition come before implementation.
- Do not treat `TECHNICAL_DIRECTION.md` as a final architecture decision.
- Do not treat proposed MVP scope or pricing as approved.
- Do not start coding until the user approves the Project Intake, MVP boundary, and implementation entry criteria.
- Update documentation when a decision changes; do not let code silently become the source of truth.

## 13. Definition of done

A task is complete only when:
- the agreed scope is implemented;
- acceptance criteria are met or deviations are documented;
- relevant checks have actually run;
- the diff has been reviewed for unrelated changes and secrets;
- documentation is updated when required;
- the user has reviewed and approved the result.

**Default rule:** if an action is outside the explicitly approved scope, do not do it.
