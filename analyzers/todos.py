from pathlib import Path
from settings import TODO_TAGS

def detect_todos(file_path: Path) -> list[tuple[int, int]]:
    todos = []

    try:
        with open(file_path, encoding="utf-8") as f:
            for line_number, line in enumerate(f, start=1):
                for tag in TODO_TAGS:
                    if tag in line:
                        todos.append((line_number, line.strip()))
    except Exception:
        pass

    return todos