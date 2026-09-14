import ast
from pathlib import Path

def detect_symbols(file_path: Path) -> tuple[int, int, int]:
    classes = 0
    methods = 0
    funtions = 0

    try:
        with open(file_path, encoding="utf-8") as f:
            tree = ast.parse(f.read())

        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                classes += 1

                for child in node.body:
                    if isinstance(child, ast.FunctionDef):
                        methods += 1

            elif isinstance(node, ast.FunctionDef):
                funtions += 1
    except Exception:
        pass

    return classes, methods, funtions