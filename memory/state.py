from typing import TypedDict, List


class QAState(TypedDict):

    project_path: str
    current_agent: str
    status: str
    result: str

    files: List[str]
    total_files: int

    analysis: List[str]
    issues_found: int

    test_cases: List[str]
    total_tests: int

    test_results: List[str]
    passed_tests: int
    failed_tests: int
    execution_time: float

    security_issues: List[str]
    security_score: int

    coverage_percentage: float
    line_coverage: float
    branch_coverage: float
    untested_files: List[str]

    bug_reports: List[dict]
    total_bugs: int

    root_causes: List[dict]
    total_root_causes: int

    qa_report: dict
    quality_score: float

    approval_status: str
    reviewer_comment: str
    retest_required: bool

    fix_suggestions: List[str]
