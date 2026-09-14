import ast
from pathlib import Path

def detect_symbols(file_path: Path) -> dict:
    classes = 0
    methods = 0
    functions = 0
    class_names = []
    method_names = []
    function_names = []

    try:
        with open(file_path, encoding="utf-8") as f:
            tree = ast.parse(f.read())

        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                classes += 1
                class_names.append(node.name)

                for child in node.body:
                    if isinstance(child, ast.FunctionDef):
                        methods += 1
                        method_names.append(child.name)

            elif isinstance(node, ast.FunctionDef):
                functions += 1
                function_names.append(node.name)
    except Exception:
        pass

    return {
        "classes": classes,
        "methods": methods,
        "functions": functions,
        "class_names": class_names,
        "method_names": method_names,
        "function_names": function_names
}