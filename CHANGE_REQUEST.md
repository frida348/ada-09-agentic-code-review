# Change Request

Change ID: CR-03

## Goal

Fix false-positive customer-name matches caused by a literal query matching only part of a Unicode character's case-folded expansion. Match complete source characters while preserving full case-fold equivalence.

## Requirements Covered

- FR-01 in REQUIREMENTS.md.
- CS-01 in SPEC.md. Retain case-insensitive literal substring matching and input order. A query of `s` must not match `ß` alone, while `ss` still matches `ß`.
- CS-02 in SPEC.md. Keep query trimming and empty-query handling intact.

## Constraints

- Follow AGENTS.md.
- Use REQUIREMENTS.md and SPEC.md as the source of truth.
- Preserve the pure in-memory search boundary and the public `search_names(names, query)` signature.
- Preserve existing tests and avoid external dependencies.

## Verification

Run `python -B scripts/verify_repo.py`. Exercise the public function with partial and full case-fold expansions. Verify input order, a valid complete occurrence, and the preexisting query-trimming tests.

## Human Approval

- Approved to implement: YES
- Approved by: Frida Pineda Alvarado, through the task conversation
- Date: 2026-12-02
