# Project instructions

For ADA-09, read CHANGE_REQUEST.md for the current assignment. TASK_UNDER_TEST.md records the ADA-08 assignment. Use REQUIREMENTS.md for the capability, SPEC.md for normative behavior and ARCHITECTURE.md for ownership. TASKS.md links changes to their criteria. See docs/REPO_MAP.md for paths.

## Commands
Use Python 3.12 and Git from the repository root. Installation requires no third-party packages. Run a sample with `python -B -c "from src.customer_search import search_names; print(search_names(['Ana'], 'an'))"`. Run tests with `python -B -m unittest discover -s tests -v`. Syntax and repository checks run with `python -B scripts/verify_repo.py`. This project has no separate style linter.

## Change rules
Edit the implementation and regression tests for the assigned change. Preserve existing tests. Keep credentials, environment files and generated caches out of Git. Publication, destructive operations, changes to the public interface or external dependencies require explicit human authorization. Stop on conflicting criteria or a required external dependency that cannot be reached.

## Definition of done
Map the change to the specification, verify the actual working tree, inspect the diff for unrelated changes and report the exact command, result and modified paths.
