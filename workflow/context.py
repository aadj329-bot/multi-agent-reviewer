from pathlib import Path
from rag.ingest import load_project_files


def load_context():

    while True:
        project_path = input(
        "Project path: "
        ).strip('"')

        if Path(project_path).exists():
            break

        print("Path does not found, please try again.")

    docs = load_project_files(project_path)

    context_text = ""

    for item in docs:
        context_text += f"""
FILE: {item['file']}

CONTENT: {item['content']}
=================================
"""

    return project_path, docs, context_text