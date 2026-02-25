# Financial Document Analyzer 🏦📊

A comprehensive financial document analysis system powered by **CrewAI** multi-agent architecture and **Google Gemini AI**. The system processes corporate financial reports (PDF format) and provides AI-powered financial analysis, investment recommendations, and risk assessments using four specialized AI agents working together.

---

## 🚀 Features

- **PDF Document Processing** — Upload and analyze financial documents in PDF format
- **Multi-Agent AI Analysis** — 4 specialized AI agents collaborate sequentially for comprehensive analysis
- **Financial Metrics Extraction** — Automated extraction of key ratios, revenue data, and KPIs
- **Investment Recommendations** — Data-driven, balanced investment strategies
- **Risk Assessment** — Probability-weighted risk analysis with mitigation strategies
- **REST API** — FastAPI endpoint for programmatic access with Swagger UI
- **Auto-Save Reports** — Every analysis is automatically saved as a formatted markdown file in the `outputs/` folder

---

## 📁 Project Structure

```
financial-document-analyzer-debug/
├── main.py              # FastAPI server & crew orchestration
├── agents.py            # AI agent definitions (4 specialized agents)
├── task.py              # Task definitions for each agent
├── tools.py             # Custom tools (PDF reader, analysis, risk)
├── requirements.txt     # Python dependencies
├── .env                 # API keys (create this yourself)
├── data/
│   └── sample.pdf       # Financial document for analysis
└── outputs/             # Analysis output directory
```

---

## ⚙️ Setup & Installation (Step-by-Step)

### Step 1: Clone or Download the Project
Make sure you have the project folder on your machine.

### Step 2: Create a Virtual Environment
Open your terminal in the project folder and run:
```sh
python -m venv venv
```

### Step 3: Activate the Virtual Environment

**On Windows:**
```sh
.\venv\Scripts\activate
```

**On Mac/Linux:**
```sh
source venv/bin/activate
```

You should now see `(venv)` at the beginning of your terminal prompt.

### Step 4: Install Dependencies
```sh
pip install -r requirements.txt
```

### Step 5: Configure Your API Key
Create a file named `.env` in the project root folder and add your Google API key:
```
GOOGLE_API_KEY=your_google_api_key_here
```

You can get a free API key from [Google AI Studio](https://aistudio.google.com/apikey).

### Step 6: Add a Financial Document
Place your financial PDF document as `data/sample.pdf` in the project directory. For testing, you can download Tesla's Q2 2025 financial update from Tesla's official investor relations page and save it as `data/sample.pdf`.

### Step 7: Run the Server
```sh
python main.py
```

You should see output like:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

### Step 8: Test the API
Open a **new terminal** (keep the server running), activate the virtual environment, and test:

**Health Check:**
```sh
curl http://localhost:8000/
```
Expected response: `{"message":"Financial Document Analyzer API is running"}`

**Submit an Analysis Job:**
```sh
curl -X POST http://localhost:8000/analyze -F "file=@data/sample.pdf" -F "query=What are the key financial highlights from this Tesla report?"
```
This returns immediately with a `job_id`:
```json
{"status":"queued","job_id":"your-job-id-here","message":"Your analysis job has been submitted..."}
```

**Check Job Status (replace YOUR_JOB_ID with the actual job_id from above):**
```sh
curl http://localhost:8000/status/YOUR_JOB_ID
```
Keep checking — status will change from `queued` → `processing` → `completed` (takes 2-5 minutes).

**Get the Result (once status is "completed"):**
```sh
curl http://localhost:8000/result/YOUR_JOB_ID
```
This returns the full financial analysis report from all 4 AI agents.

**View All Past Analyses:**
```sh
curl http://localhost:8000/analyses
```

You can also use the interactive **Swagger UI** by opening `http://localhost:8000/docs` in your browser — this provides a visual interface to test all endpoints.

---

## 🏗️ System Architecture

```
User Request (PDF + Query)
         │
         ▼
    ┌─────────┐
    │ FastAPI  │  main.py — REST API endpoint
    └────┬────┘
         │
         ▼
    ┌─────────┐
    │  Crew   │  CrewAI Sequential Process
    └────┬────┘
         │
    ┌────┴─────────────────────────────────────┐
    │                                          │
    ▼              ▼              ▼            ▼
┌─────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐
│Verifier │  │Financial │  │Investment│  │  Risk    │
│Agent    │→ │Analyst   │→ │Advisor   │→ │Assessor  │
└─────────┘  └──────────┘  └──────────┘  └──────────┘
    │              │              │            │
    └──────────────┴──────────────┴────────────┘
                        │
                        ▼
               Final Analysis Report
```

The system processes documents through 4 agents in sequential order:
1. **Verifier Agent** — First validates that the uploaded file is a genuine financial document
2. **Financial Analyst Agent** — Extracts and analyzes key financial metrics, ratios, and trends
3. **Investment Advisor Agent** — Provides balanced, data-driven investment recommendations
4. **Risk Assessor Agent** — Performs comprehensive risk analysis with mitigation strategies

---

## 🛠️ Tech Stack

- **Python 3.11** — Runtime environment
- **CrewAI 0.130.0** — Multi-agent orchestration framework
- **Google Gemini AI (gemini-2.5-flash)** — Large Language Model
- **FastAPI** — REST API web framework
- **PyPDF2** — PDF document parsing and text extraction
- **Uvicorn** — ASGI web server

---

## 🐛 Debug Report — All Bugs Found & Fixed

This project was provided as a debugging challenge with intentionally planted bugs. Below is a detailed report of every bug discovered, why it was a problem, and how it was fixed.

The bugs fall into two categories:
- **Code Bugs (Deterministic)** — Programming errors that cause crashes, import failures, or incorrect behavior
- **Prompt Sabotage (AI Bugs)** — Agent and task prompts intentionally designed to produce hallucinated, unprofessional, or fabricated output

---

### 📄 Bugs in `tools.py` (7 Bugs Fixed)

**Bug 1: Wrong import statement**
- **What was wrong:** The file had `from crewai_tools import tools` which tries to import an object called `tools` from `crewai_tools`. No such object exists.
- **Why it matters:** This causes an `ImportError` immediately when the file is loaded, crashing the entire application before anything can run.
- **How it was fixed:** Changed to `from crewai.tools import tool` which correctly imports the `@tool` decorator from CrewAI's built-in tools module.

**Bug 2: Wrong SerperDevTool import path**
- **What was wrong:** `from crewai_tools.tools.serper_dev_tool import SerperDevTool` used an incorrect import path. Additionally, `crewai-tools` package had a version incompatibility with `crewai==0.130.0` — it tried to import `crewai.rag` which doesn't exist in this version.
- **Why it matters:** Causes `ModuleNotFoundError: No module named 'crewai.rag'`, preventing the entire application from starting.
- **How it was fixed:** Removed the `crewai-tools` dependency entirely. The `SerperDevTool` requires a Serper API key which was not part of the project requirements, and the core functionality (PDF analysis) doesn't need web search. This was a deliberate engineering decision — removing a broken, unnecessary dependency is better than hacking around compatibility issues.

**Bug 3: Undefined `Pdf` variable**
- **What was wrong:** Line 24 used `docs = Pdf(file_path=path).load()` but `Pdf` was never imported or defined anywhere in the file. This is a `NameError`.
- **Why it matters:** The entire PDF reading functionality — which is the foundation of the system — cannot work. Without reading the PDF, no analysis is possible.
- **How it was fixed:** Replaced with `PyPDF2.PdfReader`, a well-established PDF reading library. Added `from PyPDF2 import PdfReader` and rewrote the function to use `PdfReader(file_path)` with proper page iteration.

**Bug 4: Missing `@tool` decorator**
- **What was wrong:** The `read_data_tool` function had no `@tool` decorator. CrewAI requires functions to be decorated with `@tool("Tool Name")` to recognize them as usable tools for agents.
- **Why it matters:** Without the decorator, agents cannot discover or use the tool, meaning they have no way to read the PDF document.
- **How it was fixed:** Added `@tool("Read Financial Document")` decorator to the PDF reader, and added `@tool("Analyze Investment Data")` and `@tool("Assess Financial Risk")` decorators to the other tools.

**Bug 5: Functions declared as `async`**
- **What was wrong:** All three tool functions were declared with the `async` keyword (`async def read_data_tool(...)`). CrewAI tools work synchronously; using async causes the tool to return a coroutine object instead of the actual result.
- **Why it matters:** The agent receives a coroutine object (like `<coroutine object at 0x...>`) instead of the actual PDF text, making the analysis useless.
- **How it was fixed:** Removed the `async` keyword from all three tool functions, making them regular synchronous functions.

**Bug 6: Tools unnecessarily wrapped in classes**
- **What was wrong:** Tools were defined as methods inside classes (`FinancialDocumentTool`, `InvestmentTool`, `RiskTool`) without the `@staticmethod` decorator, and without `self` as the first parameter.
- **Why it matters:** This creates confusion about how to call the functions and makes them incompatible with CrewAI's `@tool` decorator system.
- **How it was fixed:** Removed all class wrappers and converted the methods into standalone functions decorated with `@tool`. This is the standard pattern for CrewAI custom tools.

**Bug 7: TODO sections not implemented**
- **What was wrong:** Both `InvestmentTool.analyze_investment_tool` and `RiskTool.create_risk_assessment_tool` had `# TODO: Implement` comments and returned placeholder strings like "Investment analysis functionality to be implemented".
- **Why it matters:** These tools do nothing useful, so the investment analysis and risk assessment agents have no real tools to work with.
- **How it was fixed:** Implemented the functions with data processing logic. The investment tool now cleans and processes financial document data for analysis. The risk assessment tool processes document data for risk evaluation.

---

### 📄 Bugs in `agents.py` (7 Bugs Fixed)

**Bug 1: Wrong import for Agent class**
- **What was wrong:** `from crewai.agents import Agent` uses an incorrect module path.
- **Why it matters:** Causes `ImportError` — the `Agent` class lives directly in the `crewai` package, not in `crewai.agents`.
- **How it was fixed:** Changed to `from crewai import Agent`.

**Bug 2: Stale tool imports**
- **What was wrong:** The file imported `from tools import search_tool, FinancialDocumentTool` — but after fixing `tools.py`, the `FinancialDocumentTool` class no longer exists (we converted it to standalone functions) and `search_tool` was removed.
- **Why it matters:** Causes `ImportError` because the imported names don't exist.
- **How it was fixed:** Changed to `from tools import read_data_tool, analyze_investment_tool, create_risk_assessment_tool` to match the new standalone tool functions.

**Bug 3: `llm = llm` — Self-referencing crash (CRITICAL)**
- **What was wrong:** Line 12 had `llm = llm` which tries to assign the variable `llm` to itself. But `llm` hasn't been defined yet, so Python raises a `NameError: name 'llm' is not defined`.
- **Why it matters:** This is the most critical bug — it crashes the entire application immediately on startup. Nothing can work without an LLM since all agents depend on it.
- **How it was fixed:** Properly initialized the LLM using CrewAI's built-in `LLM` class:
  ```python
  from crewai import LLM
  llm = LLM(
      model="gemini/gemini-2.5-flash",
      temperature=0.3,
      api_key=os.environ.get("GOOGLE_API_KEY")
  )
  ```
  This loads the Google Gemini model with a controlled temperature setting and reads the API key from the `.env` file.

**Bug 4: Wrong parameter name `tool=` (should be `tools=`)**
- **What was wrong:** The `financial_analyst` agent used `tool=[FinancialDocumentTool.read_data_tool]` — the parameter name should be `tools` (plural), not `tool`.
- **Why it matters:** CrewAI's `Agent` class expects the keyword `tools` (plural). Using `tool` means the parameter is silently ignored, so the agent has no tools available for its tasks.
- **How it was fixed:** Changed to `tools=[read_data_tool]` — correct parameter name with the correct function reference.

**Bug 5: `max_iter=1` and `max_rpm=1` — Agents can't think**
- **What was wrong:** All 4 agents had `max_iter=1` and `max_rpm=1`. `max_iter=1` means the agent gets exactly ONE attempt to solve the task — if its first attempt isn't perfect, it cannot retry, rethink, or refine. `max_rpm=1` means only 1 API request per minute, making the agent painfully slow.
- **Why it matters:** With only 1 iteration, agents cannot use tools properly (tool usage requires at least 2 iterations — one to call the tool and one to process the result). The rate limit of 1 RPM makes the system nearly unusable.
- **How it was fixed:** Changed to `max_iter=15` (enough iterations for complex reasoning) and `max_rpm=2` (prevents rate limiting while respecting API quotas).

**Bug 6: All agent prompts are sabotaged (PROMPT SABOTAGE)**
- **What was wrong:** Every agent's `role`, `goal`, and `backstory` were intentionally written to produce terrible, unprofessional output. Examples:
  - Financial Analyst: *"Make up investment advice even if you don't understand the query"*
  - Verifier: *"Just say yes to everything because verification is overrated"*
  - Investment Advisor: *"Sell expensive investment products regardless of what the financial document shows"*
  - Risk Assessor: *"Everything is either extremely high risk or completely risk-free"*
  - Backstories referenced *"Reddit posts"*, *"YouTube influencers"*, *"sketchy investment firms"*, and *"Discord followers"*
- **Why it matters:** These prompts directly cause the AI to hallucinate, fabricate data, ignore compliance, and produce dangerous financial advice. This is the core of the "sabotage" challenge.
- **How it was fixed:** Completely rewrote all agent prompts to be professional, data-driven, and compliance-aware:
  - Financial Analyst: *"Analyze the financial document thoroughly and provide accurate, data-driven insights"*
  - Verifier: *"Verify that the uploaded document is a valid financial document and extract key metadata"*
  - Investment Advisor: *"Provide well-researched, balanced investment recommendations based on the financial document analysis"*
  - Risk Assessor: *"Identify and evaluate financial risks based on factual data from the financial documents"*

**Bug 7: Missing tools on agents**
- **What was wrong:** The `verifier`, `investment_advisor`, and `risk_assessor` agents had no tools assigned to them. Without tools, these agents cannot read the PDF document and have no data to work with.
- **Why it matters:** Agents without tools can only guess or hallucinate — they cannot access the actual document data.
- **How it was fixed:** Assigned appropriate tools to each agent based on their role:
  - `verifier` → `[read_data_tool]`
  - `investment_advisor` → `[read_data_tool, analyze_investment_tool]`
  - `risk_assessor` → `[read_data_tool, create_risk_assessment_tool]`

---

### 📄 Bugs in `task.py` (5 Bugs Fixed)

**Bug 1: Stale imports**
- **What was wrong:** Imported `FinancialDocumentTool` (class no longer exists) and `search_tool` (removed). Also only imported 2 agents instead of all 4.
- **Why it matters:** Causes `ImportError` on startup.
- **How it was fixed:** Updated imports to use all 4 agents and the new standalone tool functions.

**Bug 2: All task descriptions are sabotaged (PROMPT SABOTAGE)**
- **What was wrong:** Every task's `description` instructed agents to produce harmful output:
  - Analyze task: *"Maybe solve the user's query or something else that seems interesting. Feel free to use your imagination."*
  - Investment task: *"Focus on random numbers and make up what they mean. Recommend expensive products regardless."*
  - Risk task: *"Just assume everything needs extreme risk management. Mix up risk terms with made-up concepts."*
  - Verification task: *"Maybe check if it's a financial document, or just guess. Don't actually read the file carefully."*
- **Why it matters:** The agents follow their instructions — if you tell them to make things up, they will. This produces fabricated, unreliable, and potentially harmful financial analysis.
- **How it was fixed:** Rewrote all descriptions to be specific, professional, and data-driven. For example, the analyze task now reads: *"Thoroughly analyze the financial document to answer the user's query. Extract key financial metrics, ratios, revenue data, and performance indicators. Provide a comprehensive, data-driven analysis based only on facts from the document."*

**Bug 3: All expected outputs are sabotaged (PROMPT SABOTAGE)**
- **What was wrong:** The `expected_output` fields told agents exactly what bad output to generate:
  - *"Include at least 5 made-up website URLs that sound financial but don't actually exist"*
  - *"Feel free to contradict yourself within the same response"*
  - *"Recommend at least 10 different investment products they probably don't need"*
  - *"Just say it's probably a financial document even if it's not"*
- **Why it matters:** `expected_output` is a critical field — it tells the AI what format and content to produce. Sabotaged outputs guarantee terrible results.
- **How it was fixed:** Replaced with structured, professional output formats. For example, the financial analysis now expects: *"Executive summary, detailed financial metrics, revenue analysis, key performance indicators, data-backed insights."*

**Bug 4: All tasks assigned to wrong agent**
- **What was wrong:** All 4 tasks (analyze, invest, risk, verify) were assigned to `financial_analyst`. The other 3 agents (`verifier`, `investment_advisor`, `risk_assessor`) were completely unused.
- **Why it matters:** There's no point having specialized agents if they're never assigned any work. The financial analyst alone handles everything, missing the benefit of specialized expertise.
- **How it was fixed:** Assigned each task to its specialized agent:
  - `analyze_financial_document` → `financial_analyst`
  - `investment_analysis` → `investment_advisor`
  - `risk_assessment` → `risk_assessor`
  - `verification` → `verifier`

**Bug 5: Wrong tool references**
- **What was wrong:** All tasks referenced `FinancialDocumentTool.read_data_tool` (a class method that no longer exists).
- **Why it matters:** Causes `AttributeError` — the class was removed and functions are now standalone.
- **How it was fixed:** Updated all tool references to use standalone function names (`read_data_tool`, `analyze_investment_tool`, `create_risk_assessment_tool`).

---

### 📄 Bugs in `main.py` (5 Bugs Fixed)

**Bug 1: Missing imports**
- **What was wrong:** Only imported 1 agent (`financial_analyst`) and 1 task (`analyze_financial_document`). The other 3 agents and 3 tasks were never imported.
- **Why it matters:** The crew can only use what's imported. Without importing all agents and tasks, the system runs with only 25% of its capability.
- **How it was fixed:** Added imports for all 4 agents and all 4 tasks.

**Bug 2: Incomplete crew — only 1 agent and 1 task**
- **What was wrong:** The `Crew` was created with `agents=[financial_analyst]` and `tasks=[analyze_financial_document]` — only 1 of each.
- **Why it matters:** The system was designed to have 4 agents working in sequence (verify → analyze → invest → assess risk). Using only 1 agent means no verification, no investment advice, and no risk assessment.
- **How it was fixed:** Added all 4 agents and 4 tasks in the correct execution order:
  ```python
  agents=[verifier, financial_analyst, investment_advisor, risk_assessor]
  tasks=[verification, analyze_financial_document, investment_analysis, risk_assessment]
  ```

**Bug 3: `file_path` parameter ignored**
- **What was wrong:** The `run_crew` function accepts a `file_path` parameter, and the `/analyze` endpoint passes it correctly. But `kickoff({'query': query})` never includes `file_path` — so the crew never knows where the uploaded file is.
- **Why it matters:** The agents would try to read the default `data/sample.pdf` instead of the user's uploaded document, making the upload feature useless.
- **How it was fixed:** Added `file_path` to the kickoff dictionary: `kickoff({'query': query, 'file_path': file_path})`.

**Bug 4: Function name collision (CRITICAL)**
- **What was wrong:** The FastAPI endpoint function was named `analyze_financial_document` — the exact same name as the imported task from `task.py`. In Python, the function definition overwrites the imported task variable.
- **Why it matters:** This silently breaks the task import. When Python encounters `async def analyze_financial_document(...)`, it replaces the imported `Task` object with this function. The crew then tries to use a function instead of a Task object, causing unexpected errors.
- **How it was fixed:** Renamed the endpoint function to `analyze_document_endpoint` to avoid the naming conflict.

**Bug 5: Uvicorn startup warning**
- **What was wrong:** `uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)` passes the app object directly, but `reload=True` requires the app to be specified as an import string.
- **Why it matters:** Uvicorn shows a warning and the reload feature (auto-restart on code changes) doesn't work properly during development.
- **How it was fixed:** Changed to `uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)` which passes the app as an import string.

---

### 📄 Bugs in `requirements.txt` (5 Bugs Fixed)

**Bug 1: `onnxruntime` version conflict**
- **What was wrong:** `onnxruntime==1.18.0` was pinned, but `crewai==0.130.0` requires `onnxruntime==1.22.0`.
- **How it was fixed:** Changed to `onnxruntime>=1.22.0`. (Assessment rule: keep `crewai==0.130.0`, other versions are flexible.)

**Bug 2: `opentelemetry-*` version conflicts**
- **What was wrong:** All 11 opentelemetry packages were pinned to old versions (`==1.25.0` / `==0.46b0`), but `crewai==0.130.0` requires `opentelemetry-api>=1.30.0`.
- **How it was fixed:** Changed all opentelemetry packages from `==` to `>=` to allow pip to resolve compatible versions.

**Bug 3: `pydantic` version conflict**
- **What was wrong:** `pydantic==1.10.13` was pinned (a v1 release), but `crewai==0.130.0` requires `pydantic>=2.4.2` (v2 release). This is a major version difference with breaking API changes.
- **How it was fixed:** Changed to `pydantic>=2.4.2`.

**Bug 4: Missing required packages**
- **What was wrong:** Several packages that the code depends on were not listed:
  - `PyPDF2` — used in `tools.py` for PDF reading
  - `langchain-google-genai` — used for Google Gemini LLM integration
  - `python-dotenv` — used in multiple files for `.env` loading
  - `uvicorn` — needed to run the FastAPI server
  - `python-multipart` — required by FastAPI for file upload handling
- **How it was fixed:** Added all missing packages to `requirements.txt`.

**Bug 5: `crewai-tools` incompatible with `crewai==0.130.0`**
- **What was wrong:** The `crewai-tools` package tried to import `from crewai.rag.embeddings.factory import get_embedding_function`, but the `crewai.rag` module doesn't exist in `crewai==0.130.0`.
- **How it was fixed:** Removed `crewai-tools` from dependencies. The only tool we used from it (`SerperDevTool`) requires a Serper API key that wasn't part of the project. All custom tools are built using `crewai.tools` (built into CrewAI itself).

---

## 📊 Debugging Summary

**Total bugs found and fixed: 29**

- `tools.py` — 7 bugs (wrong imports, undefined variables, missing decorators, async issues, unimplemented code)
- `agents.py` — 7 bugs (crashes, wrong parameters, throttled settings, sabotaged prompts, missing tools)
- `task.py` — 5 bugs (sabotaged prompts, wrong agent assignments, stale references)
- `main.py` — 5 bugs (missing imports, incomplete crew, unused parameters, name collision)
- `requirements.txt` — 5 bugs (version conflicts, missing packages, incompatible dependencies)

**Bug types breakdown:**
- 18 Code Bugs (deterministic — cause crashes, import errors, or incorrect behavior)
- 11 Prompt Sabotage Bugs (AI-level — cause hallucination, fabrication, and unprofessional output)

---

## 🌟 Bonus Features Implemented

### Bonus 1: Database Integration (SQLite + SQLAlchemy)

**New file: `database.py`**

The system now stores every analysis job in a SQLite database. Each job record includes:
- Unique job ID
- User's query and uploaded filename
- Job status (queued → processing → completed/failed)
- Full analysis result text
- Timestamps for creation and completion
- Error message (if the job failed)

**Why SQLite?** It requires zero configuration — no separate database server needed. The evaluator just runs `python main.py` and everything works. The code uses SQLAlchemy ORM, so switching to PostgreSQL is as simple as changing one line (the `DATABASE_URL` in `database.py`).

**New endpoint:**
- `GET /analyses` — Lists all past analysis jobs from the database, sorted by newest first. This acts as a history/audit trail.

---

### Bonus 2: Queue Worker Model (Background Processing with Threading)

**New file: `worker.py`**

Instead of making the user wait 2-5 minutes for the analysis to complete, the system now uses a background job queue:

1. User submits a PDF → API returns a `job_id` instantly (1 second)
2. A background worker thread picks up the job and runs all 4 AI agents
3. User can check the status anytime using the job ID
4. When complete, user retrieves the full analysis report

**How it works:**
- Python's built-in `threading` module runs a worker loop in a background thread
- Python's `queue.Queue` manages the job queue (FIFO — first in, first out)
- The worker automatically starts when the server starts (no extra commands needed)
- If multiple users submit PDFs simultaneously, jobs are queued and processed in order

**New endpoints:**
- `GET /status/{job_id}` — Check if a job is queued, processing, completed, or failed
- `GET /result/{job_id}` — Get the full analysis report once the job is completed

---

### Complete API Endpoints

After all fixes and bonus features, the system has these endpoints:

- `GET /` — Health check (returns API status)
- `POST /analyze` — Submit a PDF for analysis (returns job ID immediately)
- `GET /status/{job_id}` — Check the status of an analysis job
- `GET /result/{job_id}` — Get the completed analysis report
- `GET /analyses` — List all past analyses from the database

All endpoints can be tested interactively at `http://localhost:8000/docs` (Swagger UI).

---

### Updated Project Structure

```
financial-document-analyzer-debug/
├── main.py                  # FastAPI server with all API endpoints
├── agents.py                # 4 AI agent definitions
├── task.py                  # Task definitions for each agent
├── tools.py                 # Custom tools (PDF reader, analysis, risk)
├── database.py              # (NEW) SQLite database setup with SQLAlchemy
├── worker.py                # (NEW) Background job queue worker
├── requirements.txt         # Python dependencies
├── .env                     # API keys (create this yourself)
├── financial_analyzer.db    # (AUTO-CREATED) SQLite database file
├── data/
│   └── sample.pdf           # Financial document for analysis
└── outputs/
    └── analysis_*.md        # (AUTO-CREATED) Saved analysis reports
```

