# OpenClaw HR

Practical workflow patterns for using OpenClaw in HR.

Built by [Mike Winkler](https://mikewinkleradvisory.com/about), an HR advisor building auditable AI-assisted HR workflows, with 16 years in HR, including 10 as an HRBP. These public materials show workflow design, failure tests, and human-review boundaries; they do not represent production client outcomes.

## Start here

1. [Selected Work](docs/selected-work.md) — six concrete projects with evidence labels and direct inspection paths
2. [Accountable Compliance Workflow Evidence Packet](examples/accountable-compliance-workflow-evidence.md) — inspect a synthetic case, a refusal-test specification, human approval points, and the review-receipt structure
3. [HR Decision Packet](skills/hr-decision-packet/) — try the released workflow for evidence-backed, human-owned people decisions; see [platform packaging](skills/hr-decision-packet/PLATFORMS.md) for ClawHub, ChatGPT, and Claude
4. [Evaluated HRBP Retrieval Benchmark](benchmarks/hrbp-retrieval/) — inspect a reproducible baseline and its documented failures

[Printable AI in HR Workflow Review Worksheet](https://mikewinkleradvisory.com/resources/ai-in-hr-workflow-review) · [HR Mission Control case study](https://mikewinkleradvisory.com/work/hr-mission-control) · [Mike Winkler Advisory](https://mikewinkleradvisory.com)

## Important disclaimer

This repository is informational only.

It is not legal advice.
It is not a production-ready compliance framework.
It is not intended for autonomous employment decisions.
It does not treat employee handbooks as executable law or certify that a policy is compliant.

Any sensitive use case involving discipline, termination, pay, leave, accommodations, investigations, protected-class issues, or legal exposure should require human HR and, where appropriate, legal review.

Handbook and policy workflows should preserve three separate layers: applicable law/regulation, written company policy, and actual operating practice. The useful work is spotting tension between those layers, not pretending AI can own the interpretation.

## Professional case study

This repository documents selected public artifacts from a broader HR applied-AI project built by an HR practitioner.

The work demonstrates how I:

- translate real HR operating problems into bounded AI workflows
- design human approval, citation, privacy, and auditability controls
- separate legal information, company policy, and operating practice
- turn early concepts into reusable patterns, runbooks, and demonstrations
- define where automation must stop and qualified human judgment must begin

Only non-sensitive patterns and synthetic examples belong here. Product internals, private data, proprietary implementation details, and commercial research are intentionally excluded.

The clearest current-MVP example is the [Compliance Command Center](use-cases/compliance-command-center.md). The public evidence packet documents workflow design, worked synthetic examples, and a refusal-test specification. It does not establish production accuracy or legal reliability.

## Evidence labels

Public artifacts use these labels so design work is not confused with production capability:

- **Current MVP** — part of the compliance-first HR Mission Control (HRMC) prototype scope
- **Prototype** — bounded design or demonstration, not production-validated
- **Synthetic benchmark** — executable evaluation on a fictional corpus; results do not establish production accuracy
- **Future research** — a possible later HRMC capability
- **Adjacent research** — related professional work, not a current HRMC feature

## Design principles

- auditable
- human-in-the-loop
- privacy-aware
- useful before impressive
- bounded rather than autonomous

## Current contents

- [Patterns](patterns/) — reusable workflow designs, controls, and judgment boundaries
- [Use cases](use-cases/) — plain-English operating cases with human-review limits
- [Examples](examples/) — synthetic worked artifacts and evidence packets
- [Runbooks](runbooks/) — repeatable operating checklists
- [Templates](templates/) — reusable packet and case-file structures
- [Benchmarks](benchmarks/) — reproducible evaluations and documented failures
- [Public skills](skills/) — HR Decision Packet, weekly HRBP briefs, and optional writing review
- [Thesis](docs/openclaw-in-hr-thesis.md) — the operating argument behind this work
- [Selected Work](docs/selected-work.md) — a portfolio-oriented inspection path through the strongest public artifacts

## Usage boundary

These materials are best treated as early patterns and design notes. They should not be treated as a substitute for legal review, information security review, privacy review, or production implementation standards.

Use synthetic data in public examples and demos. Any prototype policy draft remains subject to qualified human and legal review.

## Reviewing changes

Read the [Publication Boundary](PUBLICATION_BOUNDARY.md) and [Security Policy](SECURITY.md) before contributing. The [use-case index](use-cases/README.md) contains the page structure for new workflows.

From the repository root, run the same checks as the [repository quality workflow](.github/workflows/repository-quality.yml):

```bash
python3 scripts/check-publication-boundary.py
python3 scripts/test_publication_boundary.py
python3 scripts/check-repository-structure.py
python3 scripts/check-hrbp-weekly-decision-brief.py examples/synthetic-hrbp-weekly-decision-brief.md
```

These checks cover tracked-file publication rules, regression cases for local home paths and generated bytecode, repository structure, local Markdown link targets, and brief structure. They do not validate sources or grant publication approval; human review remains required.
