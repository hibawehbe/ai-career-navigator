# src/skill_gap.py
"""Compare CV skills against job requirements."""

def compute_skill_gap(cv: dict, job: dict) -> dict:
    """Compare CV skills against job requirements."""
    cv_skills = set(s.lower() for s in cv.get("skills", []))
    required = set(s.lower() for s in job.get("required_skills", []))
    
    matched = sorted(cv_skills & required)
    missing = sorted(required - cv_skills)
    
    match_pct = round(100 * len(matched) / len(required), 1) if required else 0
    
    return {
        "job_title": job.get("title"),
        "company": job.get("company"),
        "matched_skills": matched,
        "missing_skills": missing,
        "match_percentage": match_pct,
        "total_required": len(required),
        "total_matched": len(matched)
    }