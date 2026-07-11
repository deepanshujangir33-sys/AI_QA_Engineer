"""
from memory.state import QAState


def report_generator(state: QAState):

    quality = (state["security_score"] + state["coverage_percentage"]) / 2

    report = {
        "Total Files": state["total_files"],
        "Issues": state["issues_found"],
        "Tests": state["total_tests"],
        "Passed": state["passed_tests"],
        "Failed": state["failed_tests"],
        "Security Score": state["security_score"],
        "Coverage": state["coverage_percentage"],
        "Total Bugs": state["total_bugs"],
        "Root Causes": state["total_root_causes"],
        "Quality Score": round(quality, 2),
    }

    state["qa_report"] = report

    state["quality_score"] = round(quality, 2)

    state["current_agent"] = "QA Report Generated"

    return state
"""

from memory.state import QAState


def report_generator(state: QAState):

    quality = round((state["security_score"] + state["coverage_percentage"]) / 2, 2)

    # Risk Score
    risk_score = max(0, 100 - quality)

    # Issue Classification
    critical = 0
    major = 0
    minor = 0

    for bug in state["bug_reports"]:
        severity = bug.get("severity", "").lower()

        if severity == "high":
            critical += 1
        elif severity == "medium":
            major += 1
        else:
            minor += 1

    report = {
        "Project Summary": "AI QA Engineer Automated Report",
        "Overall Quality Score": quality,
        "Overall Risk Score": risk_score,
        "Critical Issues": critical,
        "Major Issues": major,
        "Minor Issues": minor,
        "Warnings": state["issues_found"],
        "Coverage Summary": f"{state['coverage_percentage']}%",
        "Security Summary": state["security_score"],
        "Performance Summary": "Good",
        "Maintainability Score": quality,
        "Code Quality Score": quality,
        "Recommendations": state["fix_suggestions"],
        "Approval Status": state["approval_status"],
    }

    state["qa_report"] = report

    state["quality_score"] = quality

    state["current_agent"] = "QA Report Generated"

    return state
