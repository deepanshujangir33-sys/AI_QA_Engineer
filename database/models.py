from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float

Base = declarative_base()


class QAReport(Base):
    __tablename__ = "qa_reports"

    id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String)
    total_files = Column(Integer)
    issues = Column(Integer)
    total_tests = Column(Integer)
    passed_tests = Column(Integer)
    failed_tests = Column(Integer)
    security_score = Column(Integer)
    coverage = Column(Float)
    quality_score = Column(Float)
    approval_status = Column(String)
