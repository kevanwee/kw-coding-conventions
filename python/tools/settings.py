import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SETTINGS = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["tool"]["house_checks"]
SOURCE_DIRECTORIES: list[str] = SETTINGS["source_directories"]
PUBLIC_INTERFACE_DIRECTORIES: list[str] = SETTINGS["public_interface_directories"]


def is_within(path: Path, directories: list[str]) -> bool:
    return any(path.resolve().is_relative_to(ROOT / directory) for directory in directories)
