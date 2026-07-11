import os
from dotenv import load_dotenv

from fastapi import FastAPI
from graphs.workflow import graph
from logger import logger

load_dotenv()

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_PROJECT"] = "AI_QA_Engineer"

app = FastAPI()


@app.get("/")
def home():

    logger.info("QA Analysis Started")

    result = graph.invoke(
        {
            "project_path": ".",
            "current_agent": "",
            "status": "",
            "result": "",
            "files": [],
            "total_files": 0,
            "analysis": [],
            "issues_found": 0,
            "test_cases": [],
            "total_tests": 0,
            "test_results": [],
            "passed_tests": 0,
            "failed_tests": 0,
            "execution_time": 0.0,
            "security_issues": [],
            "security_score": 100,
            "coverage_percentage": 0.0,
            "line_coverage": 0.0,
            "branch_coverage": 0.0,
            "untested_files": [],
            "bug_reports": [],
            "total_bugs": 0,
            "root_causes": [],
            "total_root_causes": 0,
            "qa_report": {},
            "quality_score": 0.0,
            "approval_status": "",
            "reviewer_comment": "",
            "retest_required": False,
            "final_status": "",
            "fix_suggestions": [],
        }
    )

    logger.info("QA Analysis Completed")

    return result


"""
from fastapi import FastAPI
from pydantic import BaseModel
from graphs.workflow import graph

app = FastAPI()  
from pydantic import BaseModel

class ProjectRequest(BaseModel):
    project_path: str


@app.post("/analyze")
def analyze(request: ProjectRequest):

    result = graph.invoke({
        "project_path": request.project_path,
        "current_agent": "",
        "status": "",
        "result": "",
        "files": [],
        "total_files": 0,
        "analysis": [],
        "issues_found": 0,
        "test_cases": [],
        "total_tests": 0,
        "test_results": [],
        "passed_tests": 0,
        "failed_tests": 0,
        "execution_time": 0.0,
        "security_issues": [],
        "security_score": 100,
        "coverage_percentage": 0.0,
        "line_coverage": 0.0,
        "branch_coverage": 0.0,
        "untested_files": [],
        "bug_reports": [],
        "total_bugs": 0,
        "root_causes": [],
        "total_root_causes": 0,
        "qa_report": {},
        "quality_score": 0.0,
        "approval_status": "",
        "reviewer_comment": "",
        "retest_required": False,
        "final_status": "",
        "fix_suggestions": [],
    })

    return {
        "quality_score": result.get("quality_score", 0),
        "security_score": result.get("security_score", 0),
        "coverage": result.get("coverage_percentage", 0),
        "total_bugs": result.get("total_bugs", 0),
        "bug_reports": result.get("bug_reports", []),
        "report": result.get("qa_report", {})
    }
"""
