from workflow.orchestrator import run_workflow


def main():
    task = """
    Review this project and identify architectural issues and suggest potential corrections.
    """

    results = run_workflow(task)

    #print(results)


if __name__ == "__main__":
    main()
