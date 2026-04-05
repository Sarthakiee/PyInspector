"""
AI Code Reviewer CLI Tool
Usage:
    python reviewer.py filename.py
"""

import ast
import sys
import pycodestyle
from typing import List, Set, Dict, Optional
from dataclasses import dataclass
from pathlib import Path


@dataclass
class CodeIssue:
    line_number: int
    issue_type: str
    message: str
    severity: str  # HIGH, MEDIUM, LOW


class AICodeReviewer:

    def __init__(self):
        self.issues: List[CodeIssue] = []
        self.source_code: str = ""
        self.ast_tree: Optional[ast.AST] = None

    def load_file(self, file_path: str) -> bool:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                self.source_code = f.read()
            return True
        except Exception as e:
            print(f"Error reading file: {e}")
            return False

    def analyze(self) -> None:
        self.issues = []

        try:
            self.ast_tree = ast.parse(self.source_code)
        except SyntaxError as e:
            self.issues.append(CodeIssue(
                e.lineno or 0,
                "syntax_error",
                str(e),
                "HIGH"
            ))
            return

        self._check_style()
        self._check_docstrings()
        self._check_variables()
        self._check_complexity()

    # ---------------- STYLE ----------------
    def _check_style(self) -> None:

        class CustomReport(pycodestyle.BaseReport):
            def __init__(self, options):
                super().__init__(options)
                self.errors = []

            def error(self, line_number, offset, text, check):
                code = super().error(line_number, offset, text, check)
                if code:
                    self.errors.append((line_number, text))
                return code

        style = pycodestyle.StyleGuide(quiet=True, reporter=CustomReport)

        temp = Path("temp.py")
        try:
            temp.write_text(self.source_code, encoding="utf-8")
            report = style.check_files([str(temp)])

            for line, text in report.errors:
                self.issues.append(CodeIssue(
                    line,
                    "style",
                    text,
                    "MEDIUM"
                ))
        finally:
            if temp.exists():
                temp.unlink()

    # ---------------- DOCSTRINGS ----------------
    def _check_docstrings(self) -> None:
        for node in ast.walk(self.ast_tree):
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                if not ast.get_docstring(node):
                    self.issues.append(CodeIssue(
                        getattr(node, "lineno", 0),
                        "docstring",
                        f"Missing docstring in {node.__class__.__name__}",
                        "MEDIUM"
                    ))

    # ---------------- VARIABLES ----------------
    def _check_variables(self) -> None:
        defined: Set[str] = set()
        used: Set[str] = set()
        builtins = set(dir(__builtins__))

        for node in ast.walk(self.ast_tree):

            if isinstance(node, ast.FunctionDef):
                defined.add(node.name)
                for arg in node.args.args:
                    defined.add(arg.arg)

            if isinstance(node, ast.Name):
                if isinstance(node.ctx, ast.Store):
                    defined.add(node.id)
                elif isinstance(node.ctx, ast.Load):
                    if node.id not in builtins:
                        used.add(node.id)

        for var in (used - defined):
            self.issues.append(CodeIssue(
                0,
                "variable",
                f"'{var}' is used but not defined",
                "HIGH"
            ))

    # ---------------- COMPLEXITY ----------------
    def _check_complexity(self) -> None:
        for node in ast.walk(self.ast_tree):
            if isinstance(node, ast.FunctionDef):
                if len(list(ast.walk(node))) > 50:
                    self.issues.append(CodeIssue(
                        node.lineno,
                        "complexity",
                        f"Function '{node.name}' is too complex",
                        "MEDIUM"
                    ))

    # ---------------- REPORT ----------------
    def get_report(self) -> str:
        if not self.issues:
            return "✅ No issues found. Code looks clean!"

        score = self._calculate_score()

        report = [
            "Code Review Report",
            "=================",
            f"Score: {score}/100\n"
        ]

        for issue in self.issues:
            loc = f"Line {issue.line_number}: " if issue.line_number else ""
            report.append(f"{issue.severity} - {loc}{issue.message}")

        return "\n".join(report)

    def _calculate_score(self) -> int:
        score = 100
        for issue in self.issues:
            if issue.severity == "HIGH":
                score -= 20
            elif issue.severity == "MEDIUM":
                score -= 10
            else:
                score -= 5
        return max(score, 0)


# ---------------- CLI ENTRY ----------------
def main():
    if len(sys.argv) < 2:
        print("Usage: python reviewer.py <filename.py>")
        return

    file_path = sys.argv[1]

    reviewer = AICodeReviewer()

    if not reviewer.load_file(file_path):
        return

    reviewer.analyze()
    print(reviewer.get_report())


if __name__ == "__main__":
    main()