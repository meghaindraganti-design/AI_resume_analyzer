import re
from typing import List, Tuple

from app.services.skills_taxonomy import SKILLS


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def extract_skills(resume_text: str, job_text: str) -> Tuple[List[str], List[str], List[str]]:
    r = normalize(resume_text)
    j = normalize(job_text)

    resume_skills = set()
    job_skills = set()

    for s in SKILLS:
        token = s.lower()
        if token in r:
            resume_skills.add(s)
        if token in j:
            job_skills.add(s)

    matched = sorted(list(resume_skills.intersection(job_skills)))
    missing = sorted(list(job_skills.difference(resume_skills)))
    resume_only = sorted(list(resume_skills.difference(job_skills)))

    return matched, missing, resume_only


def extract_years_of_experience(text: str) -> float:
    t = normalize(text)

    patterns = [
        r"(\\d+(?:\\.\\d+)?)\\s*\\+?\\s*years",
        r"(\\d+(?:\\.\\d+)?)\\s*\\+?\\s*yrs",
        r"(\\d+(?:\\.\\d+)?)\\s*year\\s+of\\s+experience",
        r"(\\d+(?:\\.\\d+)?)\\s*years\\s+of\\s+experience",
    ]

    years = []
    for p in patterns:
        for m in re.finditer(p, t):
            try:
                years.append(float(m.group(1)))
            except Exception:
                continue

    if not years:
        return 0.0
    return max(years)


def extract_education_level(text: str) -> str:
    t = normalize(text)
    if "phd" in t or "doctor of philosophy" in t:
        return "phd"
    if "master" in t or "m.s" in t or "ms " in t or "m.sc" in t:
        return "masters"
    if "bachelor" in t or "b.s" in t or "bs " in t or "b.tech" in t:
        return "bachelors"
    return "unknown"
