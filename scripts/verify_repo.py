"""Run the same checks on a workstation and in CI."""
import ast
from pathlib import Path
import subprocess
import sys


def main():
    for directory in ("src", "tests", "scripts"):
        for path in Path(directory).rglob("*.py"):
            ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
    for args in (["scripts/check_repo_contract.py"], ["-m", "unittest", "discover", "-s", "tests", "-v"]):
        subprocess.run([sys.executable, "-B", *args], check=True)
    print("VERIFY_REPO: PASS")


if __name__ == "__main__":
    main()
