from langgraph.graph import StateGraph, END

from memory.state import QAState

from agents.supervisor import supervisor
from agents.code_loader import code_loader
from agents.code_analyzer import code_analyzer
from agents.test_generator import test_generator
from agents.test_runner import test_runner
from agents.security import security_agent
from agents.coverage import coverage_agent
from agents.bug_analysis import bug_analysis
from agents.root_cause import root_cause_analysis
from agents.report import report_generator
from agents.human_review import human_review
from agents.ai_review import ai_review
from agents.code_fix import code_fix

workflow = StateGraph(QAState)

workflow.add_node("Supervisor", supervisor)
workflow.add_node("Code Loader", code_loader)
workflow.add_node("Code Analyzer", code_analyzer)
workflow.add_node("Test Generator", test_generator)
workflow.add_node("Test Runner", test_runner)
workflow.add_node("Security", security_agent)
workflow.add_node("Coverage", coverage_agent)
workflow.add_node("Bug Analysis", bug_analysis)
workflow.add_node("Root Cause", root_cause_analysis)
workflow.add_node("Report", report_generator)
workflow.add_node("Human Review", human_review)
workflow.add_node("AI Review", ai_review)
workflow.add_node("Code Fix", code_fix)

workflow.set_entry_point("Supervisor")

workflow.add_edge("Supervisor", "Code Loader")
workflow.add_edge("Code Loader", "Code Analyzer")
workflow.add_edge("Code Analyzer", "Test Generator")
workflow.add_edge("Test Generator", "Test Runner")
workflow.add_edge("Test Runner", "Security")
workflow.add_edge("Security", "Coverage")
workflow.add_edge("Coverage", "Bug Analysis")
workflow.add_edge("Bug Analysis", "Root Cause")
workflow.add_edge("Root Cause", "Report")
workflow.add_edge("Report", "Human Review")
workflow.add_edge("Human Review", "AI Review")
workflow.add_edge("AI Review", "Code Fix")
workflow.add_edge("Code Fix", END)

graph = workflow.compile()
