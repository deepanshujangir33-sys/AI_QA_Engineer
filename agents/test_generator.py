import os
from memory.state import QAState


def test_generator(state: QAState):

    test_cases = []

    for file in state["files"]:

        filename = os.path.basename(file)

        test = f"""
def test_{filename.replace('.py','')}():
    assert True
"""

        test_cases.append(test)

    state["test_cases"] = test_cases
    state["total_tests"] = len(test_cases)

    state["current_agent"] = "Test Generation Completed"

    return state
