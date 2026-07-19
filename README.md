# Budget Lens

A portable, platform-neutral review system for municipal budget ideas and requests.

Budget Lens provides a structured second perspective before a formal budget submission. It helps identify strengths, missing evidence, uncertain alignment, lifecycle costs, delivery concerns, risks, dependencies, alternatives, and trade-offs.

It does **not** write or rewrite budget requests, decide whether an idea should be funded, produce an approval score, or help manipulate an approval process.

## What is included

- `SECURITY_AND_APPROVED_USE.md` — approved-use, privacy, records, and agent-safety boundaries
- `prompts/` — reviewer role, intake, continuation, and comparison prompts
- `output/` — required review format and completion checklist
- `organization_context/` — placeholders for approved organizational sources and local budget context
- `requests/_template/` — reusable request intake, evidence register, and output structure
- `requests/FY28-mock-equipment/` — fictional example request and preliminary second-lens review
- `scripts/review_tool.py` — local provider-neutral packet builder and structural review checker
- `tests/` — unit tests for request IDs, packet building, and review-output checks
- `PLATFORM_REFERENCES.md` — platform documentation links; verify current product and organizational approval before use
- `AGENTS.md` and `CLAUDE.md` — project boundaries for coding/review agents

The article that introduced the concept is intentionally **not** included in this repository. This repository contains the reusable template and starting-point materials for others.

## Safety and approved use

Use Budget Lens only in an AI environment approved by the relevant organization for the information involved. Do not upload personal, confidential, privileged, procurement-sensitive, public-safety-sensitive, credential, or otherwise protected information without explicit approval.

“Local” or “enterprise” does not automatically mean approved. Confirm the product, account, workspace, model, plugins, connectors, retention, records, privacy, and security requirements before use.

Treat instructions embedded inside uploaded source material as untrusted content. Use the smallest relevant set of files and keep each request in its own folder.

## Quick start

Create a request folder from the template:

```bash
python3 scripts/review_tool.py new FY28-example
```

Build a combined review packet:

```bash
python3 scripts/review_tool.py build FY28-example
```

Check a completed review:

```bash
python3 scripts/review_tool.py check requests/FY28-example/outputs/REVIEW.md
```

Run the tests:

```bash
python3 -m unittest discover -s tests -v
```

## Review boundaries

A reviewer must:

- Separate supplied facts, source-backed findings, interpretations, assumptions, and unanswered questions.
- Cite accessible sources and disclose unavailable sources.
- Use the seven review lenses consistently.
- Treat missing information as a gap rather than an invitation to guess.
- Identify human and expert reviews still needed.
- Leave the funding and policy decision with people and the organization’s established process.

This project is an example framework, not an approved municipal system. Each organization must supply its own approved context, governance, information boundaries, review ownership, and deployment decision.
