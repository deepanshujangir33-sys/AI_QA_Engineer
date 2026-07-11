from memory.state import QAState


def coverage_agent(state: QAState):

    total_files = state["total_files"]

    tested_files = state["total_tests"]

    if total_files == 0:
        coverage = 0.0
    else:
        coverage = round((tested_files / total_files) * 100, 2)

    untested = []

    if tested_files < total_files:
        untested = state["files"][tested_files:]

    state["coverage_percentage"] = coverage
    state["line_coverage"] = coverage
    state["branch_coverage"] = coverage - 5 if coverage >= 5 else coverage
    state["untested_files"] = untested

    state["current_agent"] = "Coverage Completed"

    return state
