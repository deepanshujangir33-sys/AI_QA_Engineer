from memory.state import QAState


def human_review(state: QAState):

    if state["quality_score"] >= 90:

        state["approval_status"] = "Approved"

        state["reviewer_comment"] = "Project Passed QA"

        state["retest_required"] = False

    else:

        state["approval_status"] = "Rejected"

        state["reviewer_comment"] = "Project Needs Improvement"

        state["retest_required"] = True

    state["current_agent"] = "Human Review Completed"

    return state
