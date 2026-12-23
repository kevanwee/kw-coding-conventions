import ast
import io
import re
import sys
import tokenize
from pathlib import Path

from tools.settings import PUBLIC_INTERFACE_DIRECTORIES, is_within

JUSTIFICATION = r"\s+(https?://\S+|constraint: \S.*)$"
JUSTIFIED_DIRECTIVE = re.compile(r"^#\s*(noqa: [A-Z]+\d+|type: ignore\[[\w-]+\])" + JUSTIFICATION)
LICENCE_HEADER = re.compile(r"^#\s*(SPDX-|Copyright|Licen[cs]ed under)", re.IGNORECASE)
SHEBANG = re.compile(r"^#!")

Violation = tuple[int, str]


def comment_violations(source: str) -> list[Violation]:
    violations = []
    code_has_started = False
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        if token.type == tokenize.COMMENT:
            is_header = not code_has_started and LICENCE_HEADER.match(token.string)
            is_shebang = token.start == (1, 0) and SHEBANG.match(token.string)
            if not (is_header or is_shebang or JUSTIFIED_DIRECTIVE.match(token.string)):
                violations.append((token.start[0], f"comment not allowed: {token.string[:60]}"))
        elif token.type not in (tokenize.NL, tokenize.NEWLINE, tokenize.ENCODING):
            code_has_started = True
    return violations


def public_docstring_lines(tree: ast.Module) -> set[int]:
    lines = set()
    for node in ast.walk(tree):
        match node:
            case (
                ast.Module(body=[ast.Expr() as first, *_])
                | ast.ClassDef(body=[ast.Expr() as first, *_])
                | ast.FunctionDef(body=[ast.Expr() as first, *_])
                | ast.AsyncFunctionDef(body=[ast.Expr() as first, *_])
            ) if not getattr(node, "name", "").startswith("_"):
                lines.add(first.lineno)
    return lines


def docstring_violations(source: str, is_public_interface: bool) -> list[Violation]:
    tree = ast.parse(source)
    allowed_lines = public_docstring_lines(tree) if is_public_interface else set()
    violations = []
    for node in ast.walk(tree):
        match node:
            case ast.Expr(value=ast.Constant(value=str())) if node.lineno not in allowed_lines:
                violations.append((node.lineno, "docstring or bare string not allowed"))
    return violations


def violations_in(source: str, is_public_interface: bool = False) -> list[Violation]:
    return sorted(comment_violations(source) + docstring_violations(source, is_public_interface))


def main(paths: list[str]) -> int:
    failed = False
    for path in map(Path, paths):
        source = path.read_text(encoding="utf-8")
        for line, message in violations_in(source, is_within(path, PUBLIC_INTERFACE_DIRECTORIES)):
            failed = True
            print(f"{path}:{line}: {message}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
