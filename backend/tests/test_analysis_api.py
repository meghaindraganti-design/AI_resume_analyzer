import sys
from pathlib import Path

import pytest
from httpx import AsyncClient

# Add backend/ to PYTHONPATH so `app` package can be resolved
sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.main import create_app


@pytest.mark.asyncio
async def test_analyze_resume_txt_success(tmp_path):
    app = create_app()

    resume_text = (
        "Software Engineer\n"
        "3 years of experience building REST APIs using Python and FastAPI.\n"
        "Skills: Python, FastAPI, SQL, PostgreSQL, Redis, Docker, Kubernetes, AWS.\n"
        "Education: Bachelor's degree\n"
    )

    job_text = (
        "Looking for 3+ years experience. "
        "Python, FastAPI, SQL, PostgreSQL, Redis, Docker, Kubernetes, AWS."
    )

    resume_file = tmp_path / "resume.txt"
    resume_file.write_text(resume_text, encoding="utf-8")

    async with AsyncClient(app=app, base_url="http://test") as ac:
        with open(resume_file, "rb") as f:
            response = await ac.post(
                "/api/resume/analyze",
                files={
                    "resume_file": ("resume.txt", f, "text/plain")
                },
                data={
                    "job_description": job_text
                },
            )

    assert response.status_code == 200

    body = response.json()
    assert "id" in body
    assert body["overall_score"] >= 60
    assert any(s.lower() == "python" for s in body["matched_skills"])


@pytest.mark.asyncio
async def test_get_analysis_not_found():
    app = create_app()

    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/api/analysis/999999")

    assert response.status_code == 404