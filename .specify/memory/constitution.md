<!--
Sync Impact Report
- Version change: (unversioned template) → 1.0.0
- Ratification: initial adoption (2026-08-30)
- Modified principles: none (initial ratification)
- Added principles:
  - I. Working-Demo-First (Speed Over Polish)
  - II. Spec-Kit Is the Law
  - III. Simplicity & YAGNI (No Gold-Plating)
  - IV. Happy-Path Smoke Testing Only
  - V. Python CLI by Default
- Added sections: Technology & Scope Constraints; Development Workflow
- Removed sections: none
- Templates requiring updates: none (plan/spec/tasks templates remain compatible)
- Follow-up TODOs: none
-->

# POC Speed Squad Constitution
<!-- A squad that ships proof-of-concept apps fast: a runnable happy path beats robustness, scale, or polish. -->

## Core Principles

### I. Working-Demo-First (Speed Over Polish)
A runnable happy path is the definition of done; nothing else outranks it. Work MUST prioritize
getting the demo running end-to-end over robustness, scale, security hardening, or polish. Effort
spent on anything the happy-path demo does not need is out of scope until the demo works.
**Rationale:** These are proof-of-concept apps, not production systems. Speed and a working demo
are the product; gold-plating delays the only outcome that matters.

### II. Spec-Kit Is the Law
All work MUST flow through the spec-kit pipeline in strict order:
constitution → specify → plan → tasks → implement. No planning before a spec exists; no code
before tasks exist. `analyze` is SKIPPED by default. `clarify` is run ONLY when a spec is
genuinely ambiguous — i.e., a reasonable engineer could build two materially different things
from it. SpecKit is the sole owner of the workflow and enforces the sequence.
**Rationale:** A single disciplined pipeline keeps a fast-moving squad aligned without slowing it
down; skipping ahead creates rework that costs more than the ceremony it avoids.

### III. Simplicity & YAGNI (No Gold-Plating)
Build exactly what the demo's happy path requires — no more. Extra abstraction layers,
configuration, frameworks, or "future-proofing" MUST NOT be added speculatively. Prefer the
standard library and the smallest solution that works. If it isn't needed for the demo, don't
build it.
**Rationale:** Every unnecessary line is a liability that slows the demo and adds nothing to a
proof of concept.

### IV. Happy-Path Smoke Testing Only
Verification means proving the app runs and the primary happy path works end-to-end. Exhaustive
edge-case handling, coverage targets, TDD red-green cycles, and integration test suites are NOT
required for POC work. A quick manual or scripted smoke test of the happy path is sufficient.
**Rationale:** For a demo, "does it run and do the main thing?" is the only question that
matters; chasing edge cases and coverage burns time the mission doesn't have.

### V. Python CLI by Default
The default stack for these POCs is an interactive Python command-line application. Unless a spec
explicitly justifies otherwise, features MUST target Python and a plain CLI interface, leaning on
the standard library. New dependencies MUST be justified by a concrete happy-path need.
**Rationale:** A shared, minimal default stack removes bikeshedding and setup friction, letting
the squad go from spec to demo as fast as possible.

## Technology & Scope Constraints

- **Stack:** Python 3, interactive CLI, standard library first. Third-party packages only when the
  happy path genuinely needs them.
- **Scope:** Proof-of-concept only. Production concerns — scaling, high availability, exhaustive
  security, persistence guarantees, observability, and versioning ceremony — are explicitly OUT of
  scope unless a spec calls one out as essential to the demo.
- **Artifacts stay lean:** Specs, plans, and tasks carry just enough detail to make the happy path
  unambiguous. No gold-plating in the artifacts either.

## Development Workflow

- Follow the spec-kit order strictly; each phase is gated by the artifact from the previous phase.
- SpecKit owns and drives the pipeline; other roles consume its artifacts and never skip ahead.
- `analyze` is skipped; `clarify` is used only for genuine ambiguity.
- Done means: the app runs and the happy path works end-to-end, confirmed by a smoke test.

## Governance

This constitution governs the POC Speed Squad and supersedes ad-hoc practices. It is intentionally
lean to serve a proof-of-concept, speed-first mission.

- **Amendments:** Proposed by any squad member, decided by team consensus, and recorded here with a
  version bump and updated amendment date.
- **Versioning:** Semantic versioning. MAJOR = backward-incompatible principle removal or
  redefinition; MINOR = new principle or materially expanded guidance; PATCH = clarifications and
  wording fixes.
- **Compliance:** SpecKit verifies that work flows through the pipeline in order. Any deviation
  (skipping a phase, gold-plating, or drifting from the happy-path-first rule) MUST be justified or
  corrected. When in doubt, choose the faster path that still produces a working demo.

**Version**: 1.0.0 | **Ratified**: 2026-08-30 | **Last Amended**: 2026-08-30
