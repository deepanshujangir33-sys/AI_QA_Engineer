"""
import os
from memory.state import QAState

def code_loader(state: QAState):

    project_path = state["project_path"]

    python_files = []

    for root, dirs, files in os.walk(project_path):

        for file in files:

            if file.endswith(".py"):

                python_files.append(
                    os.path.join(root, file)
                )

    print("Python Files:", python_files)
    print("Total Files:", len(python_files))

    state["files"] = python_files
    state["total_files"] = len(python_files)

    state["current_agent"] = "Completed"

    return state
"""

import os
from memory.state import QAState


def code_loader(state: QAState):

    project_path = state["project_path"]

    python_files = []

    ignore_folders = {"venv", "__pycache__", ".git", ".idea", ".vscode", "node_modules"}

    for root, dirs, files in os.walk(project_path):

        # Ignore unnecessary folders
        dirs[:] = [d for d in dirs if d not in ignore_folders]

        for file in files:
            if file.endswith(".py"):
                python_files.append(os.path.join(root, file))

    print("Total Files:", len(python_files))
    print(python_files)

    state["files"] = python_files
    state["total_files"] = len(python_files)
    state["current_agent"] = "Code Loader Completed"

    return state
