import time
from memory.state import QAState


def test_runner(state: QAState):

    start_time = time.time()

    results = []

    passed = 0
    failed = 0

    for test in state["test_cases"]:

        try:
            # Abhi basic simulation
            results.append("PASS")
            passed += 1

        except Exception:
            results.append("FAIL")
            failed += 1

    end_time = time.time()

    state["test_results"] = results
    state["passed_tests"] = passed
    state["failed_tests"] = failed
    state["execution_time"] = round(end_time - start_time, 3)

    state["current_agent"] = "Test Runner Completed"

    return state
