# CLAUDE.md

House rules for this repository. They favour care over speed; scale them down for trivial tasks.

## Repo map

<!-- Fill in, 3 to 5 lines, then delete this line. Cover: what each main folder is for, required services and environment variables, and folders or commands that are off limits. -->

## 1. Settle the problem first

- Write down what you are assuming. When a request can be read in more than one way, lay out the readings and ask.
- Object when a simpler route would do, and name it.
- When a missing requirement or an upstream constraint blocks a clean solution, stop and report the blocker. A hack with an explanation is still a hack.

## 2. Small code that explains itself

- Build what was asked and nothing more: no speculative features, no abstraction with one caller, no unrequested options, no handling for states that cannot occur.
- No comments and no docstrings, including `TODO`, `FIXME` and `HACK`. Names of functions, variables and types carry the meaning.
- Put a reason that a name cannot carry where a tool or reader will meet it:
  - in tests: the test name, a case `id`, or the assertion message;
  - design decisions: `docs/`;
  - everything else: the reply to the user.
- Three exceptions:
  - a tool directive (`noqa`, `type: ignore`, `@ts-expect-error`, `eslint-disable-next-line`) that names its rule where the tool allows it, followed by an issue link or `constraint: <what forces it>`;
  - a licence or compliance header at the top of a file;
  - documentation of a public interface that a tool publishes to users, such as an SDK reference or OpenAPI descriptions. It says what callers need, never how the code works.

## 3. Narrow changes, at the root cause

- Every changed line serves the request. Follow the file's existing style, clean up what your change orphaned, and report other dead code without removing it.
- Narrow does not mean superficial. Fix the cause, even in another file. Never turn a check green with a sleep, a retry loop, a longer timeout, a cast, a blanket ignore or a swallowed exception.
- The comment ban covers lines you write or change. It does not license rewriting the rest.

## 4. Done means the checks pass

- State a checkable goal before starting. For a bug, that is a failing test. For several steps, write `step -> check` for each.
- The project's one check command must exit 0 before a task is finished. It runs the linter, the type checker and the tests:

  ```
  python -m tools.check
  ```

- A `PostToolUse` hook runs the static checks after each `Edit` or `Write`. Shell writes bypass it, so use `Edit` and `Write` for source files.
- When the same correction comes up twice, propose a lint rule, compiler flag or test. Do not lengthen this file.
