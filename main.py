from pathlib import Path
from inspector import inspect_project

def main():
    # project_path = Path(input("Project path: "))
    project_path = Path("C:\\Users\\aferrandis\\Documents\\MyProjects\\updater")
    result = inspect_project(project_path)

    print(f"\nProject: {project_path.name}")
    print(f"\nPython files: {result['python_files']}")
    print(f"Directories: {result['directories']}")
    print(f"Total files: {result['files']}")

    print(f"\nTotal Python lines: {result['python_lines']}")
    print(f"Code lines: {result['code_lines']}")
    print(f"Comments lines: {result['comments_lines']}")
    print(f"Blank lines: {result['blank_lines']}")

    print(f"\nClasses: {result['classes']}")
    print(f"Methods: {result['methods']}")
    print(f"Functions: {result['functions']}")

    print(f"\nLargest Python Files:")
    for file_name, line_count in result['largest_files']:
        print(f"  - {file_name:<30} {line_count}")

    modules = ", ".join(result["internal_modules"])
    print(f"\nInternal Modules ({len(result['internal_modules'])}): {modules}")
    deps = ", ".join(result["dependencies"])
    print(f"Dependencies ({len(result['dependencies'])}): {deps}")

    print(f"\nTODOs ({len(result['todos'])}):")
    for file_path, line_number, text in result["todos"]:
        print(f"  - {file_path}:{line_number}")
        print(f"    {text}")

if __name__ == "__main__":
    main()