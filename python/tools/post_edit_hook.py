import json
import sys
from pathlib import Path

from tools.check import run_all, static_checks
from tools.settings import SOURCE_DIRECTORIES, is_within

BLOCKING_EXIT_CODE = 2


def main() -> int:
    edited = Path(json.load(sys.stdin)["tool_input"]["file_path"])
    if edited.suffix != ".py" or not is_within(edited, SOURCE_DIRECTORIES):
        return 0
    failures = run_all(static_checks([str(edited)]))
    for name, output in failures.items():
        print(f"[{name}]\n{output}", file=sys.stderr)
    return BLOCKING_EXIT_CODE if failures else 0


if __name__ == "__main__":
    sys.exit(main())
