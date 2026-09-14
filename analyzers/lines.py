from pathlib import Path

def analyze_lines(file_path: Path) -> tuple[int, int, int, int]:
    total_lines = 0
    code_lines = 0
    comment_lines = 0
    blank_lines = 0

    try:
        with open(file_path, encoding="utf-8", errors="ignore") as f:
            for line in f:
                total_lines +=1
                stripped = line.strip()

                if not stripped:
                    blank_lines += 1
                elif stripped.startswith("#"):
                    comment_lines += 1
                else:
                    code_lines += 1
    except Exception:
        pass

    return (total_lines, code_lines, comment_lines, blank_lines)