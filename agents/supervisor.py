from memory.state import QAState


def supervisor(state: QAState):
    print("Supervisor Agent Started")

    # state["current_agent"] = "Code Loader"
    # state["status"] = "Running"
    print("Supervisor finished")

    return state
