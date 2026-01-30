import json

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.analysis import AnalysisResult
from app.schemas.analysis import AnalysisDetail, AnalyzeResponse
from app.services.nlp import extract_skills
from app.services.scoring import analyze
from app.services.text_extract import extract_text_from_upload

router = APIRouter()


@router.post("/resume/analyze", response_model=AnalyzeResponse)
async def analyze_resume(
    resume_file: UploadFile = File(...),
    job_description: str = Form(...),
    db: Session = Depends(get_db),
):
    if not job_description or not job_description.strip():
        raise HTTPException(status_code=400, detail="Job description is required.")

    filename, resume_text = await extract_text_from_upload(resume_file)
    if not resume_text or not resume_text.strip():
        raise HTTPException(status_code=400, detail="Could not extract resume text.")

    matched, missing, _resume_only = extract_skills(resume_text, job_description)
    scores = analyze(resume_text, job_description, matched, missing)

    row = AnalysisResult(
        resume_filename=filename,
        resume_text=resume_text,
        job_text=job_description,
        overall_score=scores["overall_score"],
        skill_score=scores["skill_score"],
        experience_score=scores["experience_score"],
        education_score=scores["education_score"],
        semantic_score=scores["semantic_score"],
        matched_skills_json=json.dumps(matched),
        missing_skills_json=json.dumps(missing),
        summary=scores["summary"],
    )
    db.add(row)
    db.commit()
    db.refresh(row)

    return AnalyzeResponse(
        id=row.id,
        overall_score=row.overall_score,
        skill_score=row.skill_score,
        experience_score=row.experience_score,
        education_score=row.education_score,
        semantic_score=row.semantic_score,
        matched_skills=json.loads(row.matched_skills_json),
        missing_skills=json.loads(row.missing_skills_json),
        summary=row.summary,
        created_at=row.created_at,
    )


@router.get("/analysis/{analysis_id}", response_model=AnalysisDetail)
def get_analysis(analysis_id: int, db: Session = Depends(get_db)):
    row = db.get(AnalysisResult, analysis_id)
    if not row:
        raise HTTPException(status_code=404, detail="Not found")

    return AnalysisDetail(
        id=row.id,
        overall_score=row.overall_score,
        skill_score=row.skill_score,
        experience_score=row.experience_score,
        education_score=row.education_score,
        semantic_score=row.semantic_score,
        matched_skills=json.loads(row.matched_skills_json),
        missing_skills=json.loads(row.missing_skills_json),
        summary=row.summary,
        created_at=row.created_at,
        resume_filename=row.resume_filename,
        resume_text=row.resume_text,
        job_text=row.job_text,
    )


@router.get("/analysis", response_model=list[AnalyzeResponse])
def list_analysis(limit: int = 25, db: Session = Depends(get_db)):
    rows = (
        db.query(AnalysisResult)
        .order_by(AnalysisResult.created_at.desc())
        .limit(limit)
        .all()
    )
    out = []
    for r in rows:
        out.append(
            AnalyzeResponse(
                id=r.id,
                overall_score=r.overall_score,
                skill_score=r.skill_score,
                experience_score=r.experience_score,
                education_score=r.education_score,
                semantic_score=r.semantic_score,
                matched_skills=json.loads(r.matched_skills_json),
                missing_skills=json.loads(r.missing_skills_json),
                summary=r.summary,
                created_at=r.created_at,
            )
        )
    return out
