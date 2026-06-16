# src/parser/ast_extractor.py

import ast
from dataclasses import dataclass, asdict
from typing import List, Dict, Any


# =========================
# Data Model
# =========================
@dataclass
class CodeEntity:
    type: str
    name: str
    start_line: int
    end_line: int
    params: List[str]
    docstring: str
    source: str


# =========================
# Parser Class
# =========================
class CodeParser:
    def __init__(self):
        pass

    def parse(self, code: str) -> Dict[str, List[Dict[str, Any]]]:
        """
        Main entry point

        Returns:
        {
            "functions": [...],
            "classes": [...],
            "imports": [...]
        }
        """
        tree = ast.parse(code)

        return {
            "functions": self._extract_functions(tree, code),
            "classes": self._extract_classes(tree, code),
            "imports": self._extract_imports(tree),
        }

    # =========================
    # Extract Functions
    # =========================
    def _extract_functions(self, tree, code: str):
        functions = []

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                entity = CodeEntity(
                    type="function",
                    name=node.name,
                    start_line=node.lineno,
                    end_line=getattr(node, "end_lineno", node.lineno),
                    params=[arg.arg for arg in node.args.args],
                    docstring=ast.get_docstring(node),
                    source=self._get_source_segment(code, node)
                )
                functions.append(asdict(entity))

        return functions

    # =========================
    # Extract Classes
    # =========================
    def _extract_classes(self, tree, code: str):
        classes = []

        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                entity = CodeEntity(
                    type="class",
                    name=node.name,
                    start_line=node.lineno,
                    end_line=getattr(node, "end_lineno", node.lineno),
                    params=[],
                    docstring=ast.get_docstring(node),
                    source=self._get_source_segment(code, node)
                )
                classes.append(asdict(entity))

        return classes

    # =========================
    # Extract Imports
    # =========================
    def _extract_imports(self, tree):
        imports = []

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append({
                        "type": "import",
                        "module": alias.name,
                        "alias": alias.asname
                    })

            elif isinstance(node, ast.ImportFrom):
                imports.append({
                    "type": "from_import",
                    "module": node.module,
                    "names": [alias.name for alias in node.names]
                })

        return imports

    # =========================
    # Helper: Extract Code Block
    # =========================
    def _get_source_segment(self, code: str, node):
        lines = code.split("\n")
        start = node.lineno - 1
        end = getattr(node, "end_lineno", node.lineno)
        return "\n".join(lines[start:end])