## Database setup and models
import os
from datetime import datetime
from sqlalchemy import create_engine, Column, String, Text, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite database — zero configuration, works out of the box
# To switch to PostgreSQL, change DATABASE_URL to: "postgresql://user:password@localhost/dbname"
DATABASE_URL = "sqlite:///financial_analyzer.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class AnalysisJob(Base):
    """Model to store financial analysis jobs and their results"""
    __tablename__ = "analysis_jobs"

    id = Column(String, primary_key=True, index=True)
    query = Column(String, nullable=False)
    filename = Column(String, nullable=False)
    status = Column(String, default="queued")  # queued, processing, completed, failed
    result = Column(Text, nullable=True)
    error = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)


# Create all tables
Base.metadata.create_all(bind=engine)


def get_db():
    """Get a database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
