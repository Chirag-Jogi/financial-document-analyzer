from fastapi import FastAPI, File, UploadFile, Form, HTTPException   # (EXISTING) FastAPI imports
import os                                                           # (EXISTING) File operations
import uuid                                                         # (EXISTING) For generating unique IDs

# ===== NEW IMPORTS FOR BONUS FEATURES =====
from database import SessionLocal, AnalysisJob   # (NEW) Database connection and model
from worker import job_queue                      # (NEW) Background job queue
# ===========================================

app = FastAPI(title="Financial Document Analyzer")   # (EXISTING) Create the FastAPI app


# ===== EXISTING ENDPOINT (unchanged) =====
@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}


# ===== MODIFIED ENDPOINT — now uses queue instead of waiting =====
@app.post("/analyze")
async def analyze_document_endpoint(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    """Submit a financial document for analysis.
    Returns a job ID immediately — processing happens in the background."""

    file_id = str(uuid.uuid4())                              # (EXISTING) Generate unique ID
    file_path = f"data/financial_document_{file_id}.pdf"     # (EXISTING) Create file path

    try:
        os.makedirs("data", exist_ok=True)                   # (EXISTING) Ensure data folder exists

        # (EXISTING) Save the uploaded file to disk
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        # (EXISTING) Validate query
        if query == "" or query is None:
            query = "Analyze this financial document for investment insights"

        # (NEW) Create a job record in the database with status "queued"
        db = SessionLocal()
        job = AnalysisJob(
            id=file_id,
            query=query.strip(),
            filename=file.filename,
            status="queued"
        )
        db.add(job)
        db.commit()
        db.close()

        # (NEW) Add job to background queue — worker.py will pick it up
        job_queue.put({
            "job_id": file_id,
            "query": query.strip(),
            "file_path": file_path
        })

        # (CHANGED) Instead of waiting 2-5 minutes, return immediately with a job ID
        return {
            "status": "queued",
            "job_id": file_id,
            "message": "Your analysis job has been submitted. Use /status/{job_id} to check progress."
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error submitting analysis job: {str(e)}")


# ===== NEW ENDPOINT — Check job status =====
@app.get("/status/{job_id}")
async def get_job_status(job_id: str):
    """Check the status of an analysis job (queued / processing / completed / failed)"""
    db = SessionLocal()
    job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()
    db.close()

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return {
        "job_id": job.id,
        "status": job.status,
        "query": job.query,
        "filename": job.filename,
        "created_at": str(job.created_at),
        "completed_at": str(job.completed_at) if job.completed_at else None,
        "error": job.error
    }


# ===== NEW ENDPOINT — Get analysis result =====
@app.get("/result/{job_id}")
async def get_job_result(job_id: str):
    """Get the full analysis result of a completed job"""
    db = SessionLocal()
    job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()
    db.close()

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    if job.status == "queued":
        return {"status": "queued", "message": "Job is waiting in queue. Check back shortly."}

    if job.status == "processing":
        return {"status": "processing", "message": "Analysis is in progress. Check back shortly."}

    if job.status == "failed":
        raise HTTPException(status_code=500, detail=f"Analysis failed: {job.error}")

    return {
        "status": "completed",
        "job_id": job.id,
        "query": job.query,
        "filename": job.filename,
        "analysis": job.result,
        "created_at": str(job.created_at),
        "completed_at": str(job.completed_at)
    }


# ===== NEW ENDPOINT — List all past analyses =====
@app.get("/analyses")
async def list_analyses():
    """List all past analysis jobs from the database"""
    db = SessionLocal()
    jobs = db.query(AnalysisJob).order_by(AnalysisJob.created_at.desc()).all()
    db.close()

    return {
        "total": len(jobs),
        "analyses": [
            {
                "job_id": job.id,
                "query": job.query,
                "filename": job.filename,
                "status": job.status,
                "created_at": str(job.created_at),
                "completed_at": str(job.completed_at) if job.completed_at else None
            }
            for job in jobs
        ]
    }


# (EXISTING) Start the server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
