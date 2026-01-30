from typing import Dict, List

from app.services.nlp import extract_education_level, extract_years_of_experience
from app.services.similarity import semantic_similarity


def score_skills(matched_skills: List[str], missing_skills: List[str]) -> float:
    total = len(matched_skills) + len(missing_skills)
    if total == 0:
        return 50.0
    return round((len(matched_skills) / total) * 100.0, 2)


def score_experience(resume_years: float, job_text: str) -> float:
    job_years = extract_years_of_experience(job_text)
    if job_years <= 0:
        return 70.0 if resume_years > 0 else 50.0

    ratio = resume_years / job_years if job_years else 0.0
    ratio = max(0.0, min(1.25, ratio))

    score = (ratio / 1.0) * 100.0
    score = min(100.0, score)
    return round(score, 2)


def score_education(resume_text: str, job_text: str) -> float:
    r = extract_education_level(resume_text)
    j = extract_education_level(job_text)

    rank = {"unknown": 0, "bachelors": 1, "masters": 2, "phd": 3}
    rr = rank.get(r, 0)
    jr = rank.get(j, 0)

    if jr == 0:
        return 70.0 if rr > 0 else 50.0

    if rr >= jr:
        return 100.0
    if rr == jr - 1:
        return 70.0
    return 40.0


def build_summary(
    overall: float,
    matched_skills: List[str],
    missing_skills: List[str],
    resume_years: float,
    semantic: float,
) -> str:
    parts = []
    parts.append(f"Overall match score is {overall:.0f} out of 100.")
    if matched_skills:
        parts.append(f"Matched skills: {', '.join(matched_skills[:12])}.")
    if missing_skills:
        parts.append(f"Missing skills: {', '.join(missing_skills[:12])}.")
    if resume_years > 0:
        parts.append(f"Detected {resume_years:.1f} years of experience from the resume text.")
    parts.append(f"Semantic similarity is {semantic * 100:.0f} percent.")
    return " ".join(parts)


def analyze(
    resume_text: str,
    job_text: str,
    matched_skills: List[str],
    missing_skills: List[str],
) -> Dict:
    skill_score = score_skills(matched_skills, missing_skills)

    resume_years = extract_years_of_experience(resume_text)
    experience_score = score_experience(resume_years, job_text)

    education_score = score_education(resume_text, job_text)

    semantic = semantic_similarity(resume_text, job_text)
    semantic_score = round(semantic * 100.0, 2)

    overall = (
        0.45 * skill_score
        + 0.25 * experience_score
        + 0.10 * education_score
        + 0.20 * semantic_score
    )
    overall = round(max(0.0, min(100.0, overall)), 2)

    summary = build_summary(overall, matched_skills, missing_skills, resume_years, semantic)

    return {
        "overall_score": overall,
        "skill_score": skill_score,
        "experience_score": experience_score,
        "education_score": education_score,
        "semantic_score": semantic_score,
        "summary": summary,
    }
