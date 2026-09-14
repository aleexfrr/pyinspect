from pathlib import Path
from settings import TOP_LARGEST_FILES, EXCLUDED_DIRS, STANDARD_LIBRARIES
from analyzers.dependencies import detect_dependencies
from analyzers.symbols import detect_symbols
from analyzers.todos import detect_todos
from analyzers.lines import analyze_lines


def is_excluded(path: Path) -> bool:
    return any(part in EXCLUDED_DIRS for part in path.parts)

def inspect_project(project_path: Path) -> dict:
    python_files = 0
    directories = 0
    files = 0
    python_lines = 0
    code_lines = 0
    comment_lines = 0
    blank_lines = 0
    largest_files = []
    dependencies = set()
    project_modules = set()
    classes = 0
    methods = 0
    functions = 0
    class_names = []
    method_names = []
    function_names = []
    todos = []

    for item in project_path.rglob("*"):
        if is_excluded(item):
            continue

        if item.is_dir():
            directories += 1

        elif item.is_file():
            files += 1

            if item.suffix == ".py":
                python_files += 1

                relative_path = item.relative_to(project_path)
                if len(relative_path.parts) > 1:
                    project_modules.add(relative_path.parts[0])

                symbols = detect_symbols(item)

                classes += symbols["classes"]
                methods += symbols["methods"]
                functions += symbols["functions"]

                class_names.extend(symbols["class_names"])
                method_names.extend(symbols["method_names"])
                function_names.extend(symbols["function_names"])

                (file_total_lines, file_code_lines, file_comments_lines, file_blank_lines) = analyze_lines(item)
                python_lines += file_total_lines
                code_lines += file_code_lines
                comment_lines += file_comments_lines
                blank_lines += file_blank_lines

                line_count = file_total_lines

                largest_files.append(
                    (str(item.relative_to(project_path)), line_count)
                )

                dependencies.update(detect_dependencies(item))

                for line_number, text in detect_todos(item):
                    todos.append((str(item.relative_to(project_path)), line_number, text))

    largest_files.sort(key=lambda x: x[1], reverse=True)
    largest_files = largest_files[:TOP_LARGEST_FILES]
    dependencies -= STANDARD_LIBRARIES
    dependencies -= project_modules

    return {
        "python_files": python_files,
        "directories": directories,
        "files": files,
        "python_lines": python_lines,
        "code_lines": code_lines,
        "comments_lines": comment_lines,
        "blank_lines": blank_lines,
        "largest_files": largest_files,
        "internal_modules": sorted(project_modules),
        "dependencies": sorted(dependencies),
        "classes": classes,
        "methods": methods,
        "functions": functions,
        "class_names": sorted(class_names),
        "method_names": sorted(method_names),
        "function_names": sorted(function_names),
        "todos": todos
    }