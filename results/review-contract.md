# CR-03 independent review contract

Candidate `1ca665d19be6347f13c46fcdcbcedc69e0f09f7f` on `ada09/cr-03`.

This contract was recorded from CHANGE_REQUEST.md, AGENTS.md, REQUIREMENTS.md, SPEC.md, and ARCHITECTURE.md before opening the proposed diff or verification report.

## Acceptance criteria

| Source | Observable behavior |
| --- | --- |
| REQUIREMENTS.md FR-01 | The public function searches an ordered collection of customer names and returns matching input names. |
| SPEC.md CS-01 and CHANGE_REQUEST.md | A trimmed query matches a contiguous span of whole source characters whose full case-folded text equals the full case-folded query. Matching remains literal and case-insensitive. The search rejects a hit that starts or ends inside a source character's case-folded expansion, and continues looking for a valid complete occurrence. A query of `s` excludes `ß` alone, while `ss` includes it. Matching preserves input order, original spelling, and repeated names. |
| SPEC.md CS-02 and CHANGE_REQUEST.md | Empty and whitespace-only queries yield an empty list. Leading and trailing whitespace on a nonempty query is stripped before matching. |
| ARCHITECTURE.md and CHANGE_REQUEST.md | The public `src.customer_search.search_names(names, query)` entry point and pure in-memory boundary are preserved. Library code performs no network, database, or filesystem I/O and imports no repository tooling. No external dependencies are introduced. |
| AGENTS.md and CHANGE_REQUEST.md | Preserve preexisting tests and exercise the public entry point with partial and full expansions, a complete occurrence, input order, and query trimming. Run `python -B scripts/verify_repo.py` and review the working tree for unrelated changes. |

## Verification approach

Compare the diff, candidate source, and current working tree. Confirm language APIs with the available runtime, then independently run the repository verifier and public-interface cases covering boundaries, later or overlapping matches, case-fold equivalence, order, duplicates, literals, and whitespace. Review the regression tests for assertions that would fail with the previous behavior. Report evidenced findings, remaining uncertainty, and a recommendation for the human decision owner. Review permissions permit reading source and running non-mutating checks, plus writing the two review documents.

## Review rules

- Verify the actual candidate and its tests against the criteria above. Identify the affected requirement and cite code or reproducible evidence for each finding.
- Verify real API behavior, regression sensitivity, test masking, and changes to maintenance cost. Review production behavior through the public entry point.
- Preserve dependency flow from callers and tests to `src.customer_search`. Customer-name matching and query handling belong in `src/customer_search.py`. Repository scripts drive verification and stay outside the library.
- Preserve independent, read-only review of implementation, tests, and Git state. Approval remains with the human decision owner.

## Severity

- **MUST FIX** blocks the candidate because it compromises required correctness, integrity, or the architecture boundary.
- **SHOULD FIX** describes a significant issue that can be addressed without blocking the candidate.
- **OPTIONAL** describes an improvement outside the minimum acceptance criteria.
