# kw-coding-conventions

`CLAUDE.md` guidelines and guardrails for coding.

See the rules applied to a small piece of code: <https://kevanwee.github.io/kw-coding-conventions/>

Coding agents write working code quickly. They also guess at unclear requests, build more than was asked, patch symptoms, and explain the patch in a confident comment. Each habit is small. Together they produce a codebase that nobody has fully read and that documents its own shortcuts.

This repo has two parts:

- [`CLAUDE.md`](CLAUDE.md): one page of rules, for any language. Copy it into a project and the agent reads it at the start of every session.
- [`python/`](python): the linter, check command and edit hook that enforce the mechanical rules in a Python project.

## The principles

### 1. Settle the problem first

The agent states its assumptions, asks when a request has two readings, and says so when a simpler route exists. If something blocks a clean solution, it stops and reports that.

**Why it matters:** a wrong guess is cheapest to fix before any code exists. An agent that guesses silently hands you a finished answer to a different question, and you find out in review or later.

### 2. Small code that explains itself

Build what was asked and nothing more. No comments or docstrings: names carry the meaning. Reasons that a name can't carry go in a test name, an assertion message or `docs/`.

**Why it matters:** every extra option and abstraction is something to read, test and maintain. Comments have a second problem, which is that nothing checks them. The code changes, the comment doesn't, and it is now wrong. For an agent, a comment is also the easiest place to excuse a shortcut:

```python
# Wait for the server to be ready
time.sleep(5)
```

Without the comment, the agent has to write something that says what it does, and usually that means doing it properly:

```python
wait_until_accepting_connections(server)
```

The ban has exceptions for tool directives with a stated reason, licence headers, and published API documentation.

### 3. Narrow changes, at the root cause

Every changed line serves the request. But narrow is not the same as superficial: if the cause is in another file, the fix goes there. No sleeps, retry loops, longer timeouts, casts or swallowed exceptions to turn a check green.

**Why it matters:** a small diff can be reviewed properly, and a diff padded with unrelated tidying can't. A hidden symptom comes back somewhere harder to trace.

### 4. Done means the checks pass

The goal is stated as something checkable before work starts. For a bug, that is a failing test. The task is finished when one command exits 0.

**Why it matters:** "this should work now" is a prediction. An exit code is evidence, and it reads the same whoever wrote the code.

### Behind all four: enforce, don't remind

An agent can forget a written rule, or argue its way around it, especially late in a long session. A failing check doesn't depend on memory. So whatever a tool can decide, a tool decides:

| Rule | Enforced by |
|---|---|
| No comments or docstrings | `tools/no_comments.py` |
| No sleeps, casts, blanket ignores or swallowed exceptions | Ruff rules in `pyproject.toml` |
| Types hold | mypy in strict mode |
| Behaviour holds | pytest |
| Problems surface at once | a Claude Code hook that runs the static checks after every edit |
| Assumptions, scope, root causes | your review: no linter can judge these |

When the same correction comes up twice, it becomes a lint rule or a test, not another line in `CLAUDE.md`. That keeps the page short enough to be followed.

## What it costs

The rules slow small jobs down, and banning comments is a strong position. It suits applications and internal tools. It suits teaching code, or code whose readers can't see the tests and docs, much less. Change what doesn't fit.

## Use it in a Python project

1. Copy `CLAUDE.md` and the contents of `python/`, including the hidden `.claude/` folder, into the project root. If the project already has a `pyproject.toml` or `.claude/settings.json`, merge the sections instead of overwriting.
2. Create a virtual environment in `.venv` and install `requirements-dev.txt`.
3. In `pyproject.toml`, set `source_directories` under `[tool.house_checks]`, and `files` under `[tool.mypy]`, to your code folders.
4. Fill in the repo map in `CLAUDE.md`.
5. With the environment active, run `python -m tools.check`. It exits 0 when everything passes.

Needs Python 3.12 or later. The hook is tested on Windows with Git Bash. It is written to run on macOS and Linux too, but hasn't been tested there. If Claude Code was already running, restart it so that it picks up the hook.

For another language, copy `CLAUDE.md` alone, and replace its check command with your own.

### What the comment linter allows

- `noqa: CODE` and `type: ignore[code]`, when followed by an issue link or `constraint: <reason>`.
- A shebang, and a licence header at the top of a file.
- Docstrings on public names in folders listed under `public_interface_directories`, for projects that publish generated documentation. The list is empty by default.
