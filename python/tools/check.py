import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

from tools.settings import ROOT, SOURCE_DIRECTORIES


def python_files() -> list[str]:
    return [str(path) for folder in SOURCE_DIRECTORIES for path in sorted((ROOT / folder).rglob("*.py"))]


def static_checks(files: list[str]) -> dict[str, list[str]]:
    return {
        "no-comments": [sys.executable, "-m", "tools.no_comments", *files],
        "ruff": [sys.executable, "-m", "ruff", "check", "--quiet", *files],
        "mypy": [sys.executable, "-m", "mypy", "--no-error-summary"],
    }


def run_all(commands: dict[str, list[str]]) -> dict[str, str]:
    def run(command: list[str]) -> subprocess.CompletedProcess[str]:
        return subprocess.run(command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")

    with ThreadPoolExecutor() as pool:
        results = dict(zip(commands, pool.map(run, commands.values()), strict=True))
    return {name: result.stdout + result.stderr for name, result in results.items() if result.returncode}


def main() -> int:
    commands = static_checks(python_files())
    commands["pytest"] = [sys.executable, "-m", "pytest", "-q"]
    failures = run_all(commands)
    for name in commands:
        print(f"{'FAIL' if name in failures else 'ok':4} {name}")
    for name, output in failures.items():
        print(f"\n--- {name}\n{output}")
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
