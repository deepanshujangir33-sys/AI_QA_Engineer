from memory.state import QAState


def security_agent(state: QAState):

    issues = []

    for file in state["files"]:

        try:

            with open(file, "r", encoding="utf-8") as f:

                code = f.read()

                if "password =" in code:
                    issues.append(f"{file}: Hardcoded Password Found")

                if "api_key =" in code:
                    issues.append(f"{file}: Hardcoded API Key Found")

                if "eval(" in code:
                    issues.append(f"{file}: Unsafe eval() Found")

                if "exec(" in code:
                    issues.append(f"{file}: Unsafe exec() Found")

        except Exception as e:

            issues.append(f"{file}: {e}")

    state["security_issues"] = issues

    state["security_score"] = max(0, 100 - len(issues) * 10)

    state["current_agent"] = "Security Scan Completed"

    return state
