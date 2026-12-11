import json
from pathlib import Path


RUN_DIR = Path("runs")
MAX_RUNS = 25


def save_run(history: dict) -> int:
    RUN_DIR.mkdir(exist_ok=True)

    existing_runs = sorted(
        RUN_DIR.glob("run_*.json")
    )

    run_number = len(existing_runs) + 1

    run_file = RUN_DIR / f"run_{run_number:03d}.json"

    with open(run_file, "w", encoding="utf-8") as f:
        json.dump(
            history,
            f,
            indent=2
        )

    cleanup_runs()

    return run_number


def cleanup_runs():
    runs = sorted(
        RUN_DIR.glob("run_*.json")
    )

    while len(runs) > MAX_RUNS:

        oldest = runs.pop(0)

        report_file = oldest.with_name(
            oldest.stem + "_report.md"
        )

        oldest.unlink()

        if report_file.exists():
            report_file.unlink()


def save_report(run_number: int, report: str) -> Path:
    RUN_DIR.mkdir(exist_ok=True)  

    report_path = RUN_DIR / f"run_{run_number:03d}_report.md"

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report)

    return report_path