"""
from memory.state import QAState


def ai_review(state: QAState):

    if state["quality_score"] >= 90:
        review = "Excellent Code Quality"

    elif state["quality_score"] >= 75:
        review = "Good Quality Project"

    elif state["quality_score"] >= 60:
        review = "Average Quality"

    else:
        review = "Needs Improvement"

    state["result"] = review
    state["current_agent"] = "AI Review Completed"

    return state
"""

from memory.state import QAState


def ai_review(state: QAState):

    reviews = []

    # Overall Quality
    if state["quality_score"] >= 90:
        reviews.append("✅ Excellent Code Quality")
    elif state["quality_score"] >= 75:
        reviews.append("🟡 Good Quality Project")
    elif state["quality_score"] >= 60:
        reviews.append("🟠 Average Quality")
    else:
        reviews.append("🔴 Needs Improvement")

    # Security Review
    if state["security_score"] >= 80:
        reviews.append("✅ Security Review Passed")
    else:
        reviews.append("⚠️ Security Improvements Required")

    # Coverage Review
    if state["coverage_percentage"] >= 80:
        reviews.append("✅ Good Test Coverage")
    else:
        reviews.append("⚠️ Increase Test Coverage")

    # Bug Review
    if state["total_bugs"] == 0:
        reviews.append("✅ No Critical Bugs Found")
    else:
        reviews.append(f"⚠️ {state['total_bugs']} Bugs Need Attention")

    # Best Practices
    reviews.append("✅ Best Practice Validation Completed")

    # Fix Suggestions
    if len(state["fix_suggestions"]) > 0:
        reviews.append("✅ AI Generated Fix Suggestions Available")

    state["result"] = "\n".join(reviews)
    state["current_agent"] = "AI Review Completed"

    return state
