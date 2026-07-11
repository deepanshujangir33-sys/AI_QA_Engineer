from database.db import SessionLocal
from database.models import QAReport


def save_report(state):

    db = SessionLocal()

    report = QAReport(
        project_name=state["project_path"],
        total_files=state["total_files"],
        issues=state["issues_found"],
        total_tests=state["total_tests"],
        passed_tests=state["passed_tests"],
        failed_tests=state["failed_tests"],
        security_score=state["security_score"],
        coverage=state["coverage_percentage"],
        quality_score=state["quality_score"],
        approval_status=state["approval_status"],
    )

    db.add(report)
    db.commit()
    db.close()
