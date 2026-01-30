AI Powered Resume Analyzer


What it does
Upload a resume and paste a job description.
The API extracts skills and experience signals.
It computes an explainable match score.
The UI shows a dashboard and history.


Tech
Backend: FastAPI, SQLAlchemy, scikit-learn
Frontend: React, TypeScript, Chart.js


Run backend
cd backend
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000


Run frontend
cd frontend
npm install
npm run dev


Use sample data
backend/sample_data/resume_sample.txt
backend/sample_data/job_description_sample.txt
Upload resume_sample.txt as the resume file and paste the job description text.


API
POST /api/resume/analyze
GET /api/analysis
GET /api/analysis/{id}
