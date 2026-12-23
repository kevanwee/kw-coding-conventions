# kw-coding-conventions

The `CLAUDE.md` I start projects from, and the tooling that enforces it.

| Path | What it is |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Generic house rules for coding agents. Language-neutral. |
| [`python/`](python) | Guardrails for a Python project: a linter that rejects comments and docstrings, one check command, and a Claude Code hook that runs the static checks after every edit. |

## Use it in a Python project

1. Copy `CLAUDE.md` and the contents of `python/`, including the hidden `.claude/` folder, into the project root. If the project already has a `pyproject.toml` or `.claude/settings.json`, merge the sections instead of overwriting.
2. Create a virtual environment in `.venv` and install `requirements-dev.txt`.
3. In `pyproject.toml`, set `source_directories` under `[tool.house_checks]`, and `files` under `[tool.mypy]`, to your code folders.
4. Fill in the repo map in `CLAUDE.md`.
5. With the environment active, run `python -m tools.check`. It exits 0 when everything passes.

Needs Python 3.12 or later. The hook is tested on Windows (Git Bash). It is written to run on macOS and Linux too, but has not been tested there. If Claude Code was already running, restart it so that it picks up the hook.

## What the comment linter allows

- `noqa: CODE` and `type: ignore[code]`, when followed by an issue link or `constraint: <reason>`.
- A shebang, and a licence header at the top of a file.
- Docstrings on public names in folders listed under `public_interface_directories`, for projects that publish generated documentation. The list is empty by default.
