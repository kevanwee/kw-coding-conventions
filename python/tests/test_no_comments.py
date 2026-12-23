import pytest

from tools.no_comments import violations_in


@pytest.mark.parametrize(
    "source",
    [
        pytest.param("x = 1  # explains x\n", id="inline comment"),
        pytest.param("# TODO: later\nx = 1\n", id="todo"),
        pytest.param('"""Module docstring."""\n', id="module docstring"),
        pytest.param('def f() -> None:\n    """Docstring."""\n', id="function docstring"),
        pytest.param("import os  # noqa: F401\n", id="directive without justification"),
        pytest.param("import os  # noqa\n", id="blanket directive"),
        pytest.param("x = 1\n# Copyright 2026 Someone\n", id="licence text below code"),
    ],
)
def test_rejected(source: str) -> None:
    assert violations_in(source)


@pytest.mark.parametrize(
    "source",
    [
        pytest.param("x = '# not a comment'\n", id="hash inside a string"),
        pytest.param("#!/usr/bin/env python\nx = 1\n", id="shebang"),
        pytest.param("# SPDX-License-Identifier: MIT\nx = 1\n", id="licence header"),
        pytest.param("import os  # noqa: F401 https://github.com/o/r/issues/1\n", id="issue link"),
        pytest.param("y = f()  # type: ignore[misc] constraint: no stubs\n", id="constraint"),
    ],
)
def test_accepted(source: str) -> None:
    assert not violations_in(source)


@pytest.mark.parametrize(
    ("source", "expected_violations"),
    [
        pytest.param('def f() -> None:\n    """For callers."""\n', 0, id="public docstring"),
        pytest.param('def _f() -> None:\n    """Internal."""\n', 1, id="private docstring"),
        pytest.param('x = 1\n"""Prose in a string."""\n', 1, id="bare string"),
        pytest.param("x = 1  # explains x\n", 1, id="comment"),
    ],
)
def test_public_interface_allows_only_public_docstrings(source: str, expected_violations: int) -> None:
    assert len(violations_in(source, is_public_interface=True)) == expected_violations
