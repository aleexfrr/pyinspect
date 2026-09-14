import ast
from pathlib import Path

def detect_dependencies(file_path: Path) -> set[str]:
    dependencies = set()

    try:
        with open(file_path, encoding="utf-8") as f:
            tree = ast.parse(f.read())

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    dependency = alias.name.split(".")[0]
                    dependencies.add(dependency)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    dependency = node.module.split(".")[0]
                    dependencies.add(dependency)
    except Exception:
        pass

    return dependencies