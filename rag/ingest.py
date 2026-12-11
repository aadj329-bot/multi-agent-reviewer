from pathlib import Path


def load_project_files(project_path: str):
    documents = []

    EXCLUDE_DIRS = {
            ".venv",
            "venv",
            ".git",
            ".pycache",
            ".__pycache__",
            "archive",
            "notes"
    }
    

    for file in Path(project_path).rglob("*.py"):
        if any(part in EXCLUDE_DIRS for part in file.parts):
            continue

        try:
            content = file.read_text(encoding="utf-8")

            documents.append(
                {
                    "file": str(file),
                    "content": content
                }
            )

        except Exception as e:
            print(f"Skipping {file}: {e}")

    return documents
            