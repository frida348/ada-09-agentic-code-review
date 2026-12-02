# Coder Agent Report

## Change

- Change ID `CR-03`
- Branch `ada09/cr-03`
- Base commit `44d9622d57bd1045bf4c4c657fa697c7b536e93b`

## Requirements Covered

- **FR-01** Search an ordered collection of customer names by a text query.
- **CS-01** Match case-insensitive literal substrings over complete source characters and preserve input order. Full Unicode case-fold equivalents still match.
- **CS-02** Trim query edges and return an empty list for blank queries.

## Implementation Plan

1. Retain the public entry point and query normalization.
2. Search for the folded query literally. If the name contains an expansion, compute folded offsets for its original character boundaries. Continue through overlapping occurrences until both endpoints align with those boundaries.
3. Add public-interface regression tests and run the repository verification command.

## Files Changed

- `src/customer_search.py` checks source-character boundaries when a name with a case-fold expansion contains a candidate match.
- `tests/test_customer_search.py` adds three public-interface regression tests.
- `results/coder-report.md` records implementation and verification evidence.

## Tests Added / Updated

- `test_rejects_substrings_that_split_a_case_fold_expansion` covers both sides of an expansion using `ß` and the dotted capital `İ`.
- `test_matches_full_case_folds_in_input_order` tests `ss` against `ß`, checks order across expanded and ordinary names, and exercises both a ligature query and a dotted-I name.
- `test_finds_a_complete_occurrence_after_a_partial_occurrence` covers both a later complete occurrence and an overlapping complete occurrence.

## Commands Executed

| Command | Result |
| --- | --- |
| `python --version` | Python 3.12.10 |
| `python -B -m unittest discover -s tests -v` | Before the implementation, the tests reported five expected assertion failures across two regression methods. The inherited tests passed. |
| `python -B scripts/verify_repo.py` | Exit 0 and `VERIFY_REPO: PASS` after the implementation. |
| `git diff --check` | Exit 0. |
| `git diff -- src/customer_search.py tests/test_customer_search.py` | Inspected the final source and test changes for scope. |
| `git status --short` | Confirmed the working-tree paths. |

An additional cross-check compared the public function to a direct enumeration of source substrings with this PowerShell command.

```powershell
@'
from itertools import product
from src.customer_search import search_names

alphabet = 'aAsS\u00df\ufb03\u0130i\u0307f'
names = [''.join(parts) for length in range(4) for parts in product(alphabet, repeat=length)]
queries = [''.join(parts) for length in range(3) for parts in product(alphabet, repeat=length)]
queries += ['\t SS \n', '  ', '\t\ufb03  ']
for query in queries:
    term = query.strip().casefold()
    expected = [
        name for name in names
        if term and any(name[start:end].casefold() == term
                        for start in range(len(name))
                        for end in range(start + 1, len(name) + 1))
    ]
    assert search_names(names, query) == expected, ascii(query)
print(f'{len(names) * len(queries):,} name/query pairs equivalent to whole-source substring enumeration')
'@ | python -B -
```

## Verification Result

The repository command passed Python syntax checks, the repository contract and all six tests, including the inherited trimming and blank-query tests. The substring cross-check agreed for all 126,654 name/query pairs.

## Assumptions

- A source character is a Unicode code point as represented by a Python `str` element.
- Matching uses the default Unicode case folding provided by Python 3.12.

## Known Limitations

- Matching uses code-point boundaries. A grapheme cluster made of separate code points can contain a match at a boundary between them.
- Candidate names with case-fold expansions require an auxiliary set with one offset per original character boundary. Rejected candidate occurrences may require additional substring searches.

## Self-Check

- [x] Scope respected
- [x] Existing tests preserved
- [x] Public API and standard-library dependency boundary respected
- [x] Ready for independent review

Approval remains with the human reviewer.
