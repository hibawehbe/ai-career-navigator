# src/roadmap_generator.py
"""Generate learning roadmaps for missing skills."""

RESOURCE_MAP = {
    "python": ["Python.org tutorial", "CS50P (Harvard, free)", "Automate the Boring Stuff"],
    "sql": ["Mode Analytics SQL tutorial", "SQLZoo (free)", "W3Schools SQL"],
    "machine learning": ["Andrew Ng's ML Specialization (Coursera)", "Kaggle Learn"] ,
    "deep learning": ["fast.ai Practical Deep Learning", "Deep Learning Specialization"],
    "tensorflow": ["TensorFlow Official Guides", "TensorFlow in Practice"],
    "pytorch": ["PyTorch 60-minute Blitz", "Deep Learning with PyTorch"],
    "nlp": ["Hugging Face NLP Course", "Speech and Language Processing"],
    "react": ["React Official Docs", "Full Stack Open - React"],
    "django": ["Django Official Tutorial", "Django for Beginners"],
    "docker": ["Docker Get Started Guide", "Docker Mastery (Udemy)"],
    "aws": ["AWS Cloud Practitioner Essentials", "AWS Solutions Architect"],
    "power bi": ["Microsoft Learn Power BI", "DataCamp Power BI"],
    "excel": ["Microsoft Excel Fundamentals", "Excel Skills for Business"],
    "project management": ["Google Project Management (Coursera)", "PMI Basics"],
    "communication": ["Communication Skills (Coursera)", "Toastmasters"],
}

FOUNDATIONAL = {"python", "sql", "excel", "git", "statistics", "communication"}

def generate_roadmap(missing_skills: list, job_title: str = "") -> dict:
    """Generate structured learning roadmap."""
    if not missing_skills:
        return {"steps": [], "message": "✅ You have all required skills!"}
    
    # Order: foundational first
    ordered = sorted(
        missing_skills,
        key=lambda s: (s.lower() not in FOUNDATIONAL, s.lower())
    )
    
    steps = []
    for i, skill in enumerate(ordered, 1):
        resources = RESOURCE_MAP.get(skill.lower(), [
            f"Search for '{skill}' courses on Coursera, YouTube, or freeCodeCamp"
        ])
        steps.append({
            "step": i,
            "skill": skill,
            "resources": resources[:3]
        })
    
    weeks = max(1, len(steps) // 2)
    
    return {
        "job_title": job_title,
        "steps": steps,
        "total_skills": len(steps),
        "estimated_weeks": weeks,
        "missing_skills": missing_skills
    }