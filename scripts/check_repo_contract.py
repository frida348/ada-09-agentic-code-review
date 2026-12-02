"""Check discoverability and sensitive tracked paths from the repository root."""
import subprocess
from pathlib import Path

REQUIRED = ("AGENTS.md", "README.md", "REQUIREMENTS.md", "SPEC.md", "ARCHITECTURE.md",
            "TASKS.md", "TASK_UNDER_TEST.md", "docs/REPO_MAP.md", "scripts/verify_repo.py")


def main():
    missing = [name for name in REQUIRED if not Path(name).is_file()]
    tracked = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    forbidden = [p for p in tracked if Path(p).name.lower() in {".env", "mcp_config.json"}]
    for name in missing:
        print("Missing required file:", name)
    for name in forbidden:
        print("Forbidden tracked path:", name)
    return int(bool(missing or forbidden))


if __name__ == "__main__":
    raise SystemExit(main())
