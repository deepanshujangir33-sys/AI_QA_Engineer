from memory.state import QAState


def code_fix(state: QAState):

    suggestions = []

    if state["issues_found"] > 0:

        suggestions.append("Remove print statements.")
        suggestions.append("Complete TODO comments.")
        suggestions.append("Improve code readability.")

    if state["security_score"] < 80:

        suggestions.append("Store passwords in .env")
        suggestions.append("Remove hardcoded API Keys")

    if state["coverage_percentage"] < 80:

        suggestions.append("Increase Test Coverage")

    if state["failed_tests"] > 0:

        suggestions.append("Fix Failed Test Cases")

    if len(suggestions) == 0:

        suggestions.append("No Fix Required")

    state["fix_suggestions"] = suggestions

    state["current_agent"] = "Code Fix Generated"

    return state
