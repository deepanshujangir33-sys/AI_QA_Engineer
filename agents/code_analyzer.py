from memory.state import QAState


def code_analyzer(state: QAState):

    analysis = []

    for file in state["files"]:

        try:
            with open(file, "r", encoding="utf-8") as f:

                code = f.read()

                if "print(" in code:
                    analysis.append(f"{file} : print statement found")

                if "TODO" in code:
                    analysis.append(f"{file} : TODO found")

                if len(code) == 0:
                    analysis.append(f"{file} : Empty File")

        except Exception as e:
            analysis.append(f"{file} : Error {e}")

    state["analysis"] = analysis
    state["issues_found"] = len(analysis)

    state["current_agent"] = "Analysis Completed"

    return state
