# PR Evidence

## Change

- Change ID: CR-03
- Pull request: [#1](https://github.com/frida348/ada-09-agentic-code-review/pull/1), `ada09/cr-03` into `main`
- Local base commit: `44d9622d57bd1045bf4c4c657fa697c7b536e93b`
- Local final implementation commit: `1ca665d19be6347f13c46fcdcbcedc69e0f09f7f`
- GitHub base: [`a0d4ddc`](https://github.com/frida348/ada-09-agentic-code-review/commit/a0d4ddc1d29d9db59f0fe8605180ff17915af9df)
- GitHub final implementation: [`f5a4baf`](https://github.com/frida348/ada-09-agentic-code-review/commit/f5a4baf59d0756529e2854d0e99622ec7d89f180)

The implementation was frozen at the initial candidate. The subsequent evidence commit records the outcome of the review. The [run context](run-context.md) maps the local and GitHub history.

## Requirements and acceptance criteria

- FR-01, ordered customer-name search. [Requirements](../REQUIREMENTS.md)
- CS-01, case-insensitive literal substring matching in input order. CR-03 requires the matched span to begin and end on original code-point boundaries. [Specification](../SPEC.md) and [approved change](../CHANGE_REQUEST.md)
- CS-02, query edge trimming and empty results for blank queries. [Specification](../SPEC.md)

## Implementation

- [Coder report](coder-report.md), [candidate diff](pr.diff), and [candidate commit list](commits.txt)
- `src/customer_search.py` compares folded occurrence endpoints with original character boundaries.
- `tests/test_customer_search.py` adds three methods through the public interface for partial folds, full equivalence with preserved order, and valid later or overlapping occurrences.
- The final implementation is the `feat: implement CR-03` commit. The only review finding was deferred, so a fix commit was unnecessary.

## Verification

| Check | Result |
| --- | --- |
| Repository verifier | `python -B scripts/verify_repo.py` returned `VERIFY_REPO: PASS` initially and at re-review. |
| Tests | Six passing unittest methods. Three inherited and three new. |
| Syntax and patch checks | The verifier parsed Python source and `git diff --check main...1ca665d` completed without diagnostics. |
| Repository contract and tracked-path check | Required files were present and neither configured forbidden basename was tracked. |
| GitHub Actions | [Run 46833164201](https://github.com/frida348/ada-09-agentic-code-review/actions/runs/46833164201) passed on the published implementation. |

[Verification report](verification-report.md) and [initial raw output](initial-verification.txt)

## Independent review

A fresh reviewer session read the contract, inspected the committed diff, checked the Python APIs at runtime, and compared the matcher with original-substring enumeration across 78,720 generated pairs. The reviewer also ran the new tests against the baseline and confirmed that they detected the bug.

| MUST FIX | SHOULD FIX | OPTIONAL |
| --- | --- | --- |
| 0 | 0 | 1 |

[Review contract](review-contract.md) and [independent review report](review-report.md)

## Human decisions

| Accepted | Modified | Rejected | Deferred |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 1, CR03-R01 |

Frida deferred the performance optimization for unusually long inputs and authorized re-review. [Human review decisions](human-review-decisions.md)

## Re-review

The independent reviewer verified that the final source and tests match the original candidate byte for byte and reran the verification gate and generated cases. The deferred finding remains recorded. [Re-review report](re-review-report.md)

| Resolved | Partially resolved | Not resolved among accepted or modified | New MUST FIX |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |

## Traceability

| Requirement or AC | Task | Implementation | Tests | Review finding |
| --- | --- | --- | --- | --- |
| FR-01 | Preserve ordered name search | [Public entry point](../src/customer_search.py#L1) | [Inherited order test](../tests/test_customer_search.py#L7) and [full-fold order test](../tests/test_customer_search.py#L18) | CR03-R01, optional |
| CS-01 | Require complete original character boundaries and continue after a partial hit | [Private matcher](../src/customer_search.py#L9) | [Partial and full folds](../tests/test_customer_search.py#L13) and [overlap regression](../tests/test_customer_search.py#L25) | CR03-R01, optional |
| CS-02 | Preserve query normalization | [Normalization and blank guard](../src/customer_search.py#L3) | [Blank and whitespace cases](../tests/test_customer_search.py#L29) | None |

## Remaining risks and technical debt

CR03-R01 tracks repeated substring searches on exceptionally long inputs with overlapping partial occurrences. If long unrestricted inputs become part of the workload, remeasure and evaluate single-pass occurrence matching. The current change uses Python Unicode code-point boundaries, so adjacent code points in a grapheme cluster retain separate boundaries.

## Final human decision

- [ ] NOT READY
- [x] READY FOR HUMAN MERGE

Approved by Frida Pineda Alvarado through the task conversation on 2026-12-02. The PR remains open for a human-controlled merge.
