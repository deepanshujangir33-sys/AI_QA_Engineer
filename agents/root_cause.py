from memory.state import QAState


def root_cause_analysis(state: QAState):

    root_causes = []

    for bug in state["bug_reports"]:

        severity = bug["severity"]

        if severity == "High":
            cause = "Critical coding issue"
            fix = "Immediate code review required"

        elif severity == "Medium":
            cause = "Coding standard violation"
            fix = "Refactor the affected code"

        else:
            cause = "Minor issue"
            fix = "Fix during next development cycle"

        root_causes.append({"bug_id": bug["bug_id"], "cause": cause, "fix": fix})

    state["root_causes"] = root_causes
    state["total_root_causes"] = len(root_causes)

    state["current_agent"] = "Root Cause Analysis Completed"

    return state
