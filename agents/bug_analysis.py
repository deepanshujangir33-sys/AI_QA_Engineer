import os
from memory.state import QAState


def bug_analysis(state: QAState):

    bugs = []

    bug_id = 1

    for file in state["files"]:

        try:

            with open(file, "r", encoding="utf-8") as f:

                lines = f.readlines()

                for i, line in enumerate(lines):

                    if "TODO" in line:

                        bugs.append(
                            {
                                "bug_id": bug_id,
                                "severity": "Low",
                                "file": os.path.basename(file),
                                "line": i + 1,
                                "description": "TODO found in code",
                            }
                        )

                        bug_id += 1

                    if "print(" in line:

                        bugs.append(
                            {
                                "bug_id": bug_id,
                                "severity": "Medium",
                                "file": os.path.basename(file),
                                "line": i + 1,
                                "description": "Print statement found",
                            }
                        )

                        bug_id += 1

        except Exception as e:

            bugs.append(
                {
                    "bug_id": bug_id,
                    "severity": "High",
                    "file": os.path.basename(file),
                    "line": 0,
                    "description": str(e),
                }
            )

            bug_id += 1

    state["bug_reports"] = bugs

    state["total_bugs"] = len(bugs)

    state["current_agent"] = "Bug Analysis Completed"

    return state
