# Run Context

- Change: CR-03
- Repository: ADA-09 Agentic Code Review
- Source project: ADA-08, commit `67d98d0296482bfc8d4fa9fea4fcd0cbed612859`
- Base branch: `main`
- Base commit: `44d9622d57bd1045bf4c4c657fa697c7b536e93b`
- Work branch: `ada09/cr-03`
- Environment: Windows, Python 3.12.10, Git 2.55.0.windows.3
- Dependencies: Python standard library and Git
- Baseline check: `python -B scripts/verify_repo.py` passed all three inherited tests.
- Baseline reproduction: `search_names(["ß"], "s")` returned `["ß"]`, exposing a partial case-fold match that the inherited suite did not cover.
- Gate 0: Frida authorized CR-03 after the concrete `s` / `ß` / `ss` behavior was presented.

## GitHub publication

- Pull request [#1](https://github.com/frida348/ada-09-agentic-code-review/pull/1) compares `ada09/cr-03` with `main`.
- The GitHub base `a0d4ddc1d29d9db59f0fe8605180ff17915af9df` includes the code, tests, contract, and tooling from the local base.
- The GitHub candidate `f5a4baf59d0756529e2854d0e99622ec7d89f180` mirrors the five paths in local candidate `1ca665d19be6347f13c46fcdcbcedc69e0f09f7f`. The source and test file contents were compared against GitHub.
- The public repository was initialized separately and omits ADA-08's private historical artifacts. GitHub commit IDs therefore differ from the local rehearsal IDs.
