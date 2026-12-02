# CR-03 independent review report

## Review identity and scope

| Field | Value |
| --- | --- |
| Change | CR-03, Unicode case-fold boundaries in customer-name search |
| Branch | `ada09/cr-03` |
| Candidate inspected | `1ca665d19be6347f13c46fcdcbcedc69e0f09f7f` |
| Baseline | `main` at `44d9622d57bd1045bf4c4c657fa697c7b536e93b` |
| Role | Independent Reviewer Agent in a fresh session separate from implementation |
| Model | Codex, based on GPT-6. The exact model variant and build were unavailable in the reviewer session. |
| Tools and permissions | Local PowerShell reads, Git inspection, and Python 3.12.10 with `-B`. Source, tests, Git index and refs, and external systems were read-only for this review. Write access was limited to the review contract and this report. |

The acceptance criteria and verification approach were recorded before reading the patch or the initial verification report. The review rules and severity definitions were added explicitly during report preparation. The patch snapshot matched `git diff main...HEAD` and covered `CHANGE_REQUEST.md`, `results/coder-report.md`, `results/run-context.md`, `src/customer_search.py`, and `tests/test_customer_search.py`. The tracked working tree matched the candidate during the independent checks. Later concurrent documentation edits left the inspected implementation and tests unchanged. [Review contract](review-contract.md), [Patch](pr.diff), [Initial verification](verification-report.md)

## Requirements verified

| Requirement | Review evidence |
| --- | --- |
| FR-01 | The public entry point returns original names in input order. The inherited order test, the new expansion-order test, and an independent case with duplicate names passed. |
| CS-01 | Both endpoints of a folded hit must coincide with source-character boundaries. `s` excluded `ß`, `ss` included it, and tests covered splits from either side, dotted I, ligatures, and complete occurrences after or overlapping a partial one. Independent cases checked literal punctuation, uppercase sharp S, and decomposed dotted I. [Implementation](../src/customer_search.py#L9), [Tests](../tests/test_customer_search.py#L13) |
| CS-02 | Query trimming and empty-query handling remained at the public entry point. Both inherited methods passed, and independent cases covered Unicode whitespace and a trimmed query matching an expansion. [Implementation](../src/customer_search.py#L1), [Tests](../tests/test_customer_search.py#L30) |
| Architecture and dependencies | The runtime signature was `(names: list[str], query: str) -> list[str]`. The matching rules live in the library, which uses local strings and a set of offsets, with no imports or I/O. Tests depend on the library through its public entry point. [Architecture](../ARCHITECTURE.md), [Implementation](../src/customer_search.py#L1) |
| Existing tests | The candidate inserted three methods and preserved the three inherited methods. All six call the public interface with the standard library's `unittest`. [Tests](../tests/test_customer_search.py) |

The boundary calculation uses Unicode code points, consistent with the character model of Python `str`. Adjacent code points in a decomposed string retain their individual boundaries.

## Independent verification

| Check | Evidence |
| --- | --- |
| Repository verification | `python -B scripts/verify_repo.py` exited 0 with `VERIFY_REPO: PASS`. All six tests passed. The runner parsed Python syntax and checked the repository contract, including its two configured forbidden tracked basenames. [Verifier](../scripts/verify_repo.py), [Contract check](../scripts/check_repo_contract.py#L9) |
| Patch hygiene | `git diff --check main...1ca665d` and `git diff --exit-code HEAD --` exited 0. The review found no unrelated implementation changes. |
| Actual APIs | Python 3.12.10 confirmed that `str.casefold()` returned a nonempty fold for each of the 1,114,112 code point values and that folding their concatenation matched concatenating the individual folds. A direct `str.find(term, offset)` probe found overlapping starts and returned `-1` after the last hit. A direct `str.strip()` probe removed the checked edge whitespace. |
| Public behavior | An inline `python -B -` check passed eight specific cases and 78,720 generated name/query pairs. It computed each expected result by enumerating original substrings and comparing their folds with the trimmed and folded query. |
| Regression sensitivity | Running the candidate tests against the baseline implementation loaded in memory produced five expected assertion failures in two new methods. The inherited methods and the positive full-fold method passed. Four in-memory variants were also tested. Accepting one aligned endpoint caused five assertion failures, stopping at the first partial occurrence caused one, skipping overlapping occurrences caused one, and replacing case folding with lowercase caused two. The variants reproduced assertion failures without test errors or changes to working-tree files. |

## Findings

### CR03-R01 — OPTIONAL — Performance

**Requirement.** FR-01 and CS-01, ordered substring search. **Location.** [src/customer_search.py:25](../src/customer_search.py#L25)

**Evidence.** The loop calls `str.find` again for each folded hit whose endpoints are misaligned. For a name consisting of an even number `n` of `ß` characters and a query of `n + 1` consecutive `s` characters, the folded name has `n` overlapping hits. Every hit has an odd length while the legal boundaries are all even offsets. On Python 3.12.10, the median of three runs for the public function grew from 7.75 ms at 2,048 source characters to 24.47 ms at 4,096, 94.63 ms at 8,192, and 317.34 ms at 16,384. Each run returned the correct empty list.

```powershell
@'
from statistics import median
from time import perf_counter
from src.customer_search import search_names

for size in (2048, 4096, 8192, 16384):
    name = "\u00df" * size
    query = "s" * (size + 1)
    samples = []
    for _ in range(3):
        start = perf_counter()
        assert search_names([name], query) == []
        samples.append(perf_counter() - start)
    print(size, median(samples))
'@ | python -B -
```

**Issue and risk.** Each search can recompare much of a long run of identical folded characters, leading to near-quadratic growth for this input family. Repeated unusually long strings can delay a batch. The measured input sizes are atypical for customer names and the change request defines no latency target.

**Action.** If callers are expected to submit long unrestricted strings, use a single-pass occurrence search that validates both source boundaries for every hit. Preserve the overlap regression test and measure the long-input case after any performance change.

## Recommendation

**MUST FIX 0, SHOULD FIX 0, OPTIONAL 1**

Proceed to the human approval gate with the candidate as reviewed. The optional performance finding requires a follow-up decision only if long unrestricted inputs are part of the intended workload. Merge approval remains with the human owner.
