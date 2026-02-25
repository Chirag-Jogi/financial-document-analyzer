## Background Worker for processing analysis jobs
import threading
import queue
import os
from datetime import datetime

from crewai import Crew, Process
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from task import analyze_financial_document, investment_analysis, risk_assessment, verification
from database import SessionLocal, AnalysisJob

# Job queue for background processing
job_queue = queue.Queue()


def process_job(job_id: str, query: str, file_path: str):
    """Process a single analysis job in the background"""
    db = SessionLocal()
    try:
        # Update status to processing
        job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()
        if job:
            job.status = "processing"
            db.commit()

        # Run the crew
        financial_crew = Crew(
            agents=[verifier, financial_analyst, investment_advisor, risk_assessor],
            tasks=[verification, analyze_financial_document, investment_analysis, risk_assessment],
            process=Process.sequential,
        )

        response = financial_crew.kickoff({'query': query, 'file_path': file_path})

        # Build full report from all tasks
        full_report = ""
        if hasattr(response, 'tasks_output') and response.tasks_output:
            for task_output in response.tasks_output:
                task_name = task_output.name if hasattr(task_output, 'name') and task_output.name else 'Task Output'
                task_content = task_output.raw if hasattr(task_output, 'raw') else str(task_output)
                full_report += f"## {task_name}\n\n{task_content}\n\n---\n\n"
        else:
            full_report = str(response)

        # Save output file
        output_file = f"outputs/analysis_{job_id}.md"
        os.makedirs("outputs", exist_ok=True)
        with open(output_file, "w", encoding="utf-8") as out:
            out.write(f"# Financial Analysis Report\n\n")
            out.write(f"**Query:** {query}\n\n")
            out.write(f"**File:** {os.path.basename(file_path)}\n\n")
            out.write(f"---\n\n")
            out.write(full_report)

        # Update job as completed
        job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()
        if job:
            job.status = "completed"
            job.result = full_report
            job.completed_at = datetime.utcnow()
            db.commit()

    except Exception as e:
        # Update job as failed
        job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()
        if job:
            job.status = "failed"
            job.error = str(e)
            job.completed_at = datetime.utcnow()
            db.commit()

    finally:
        # Clean up uploaded file
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass
        db.close()


def worker_loop():
    """Background worker that continuously processes jobs from the queue"""
    while True:
        job_data = job_queue.get()
        if job_data is None:
            break
        process_job(**job_data)
        job_queue.task_done()


# Start the background worker thread
worker_thread = threading.Thread(target=worker_loop, daemon=True)
worker_thread.start()
