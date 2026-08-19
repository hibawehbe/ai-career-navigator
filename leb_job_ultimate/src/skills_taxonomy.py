# src/skills_taxonomy.py
"""Curated list of common skills grouped by category."""

SKILLS_TAXONOMY = {
    "Programming Languages": [
        "python", "java", "javascript", "typescript", "c++", "c#", "sql",
        "r", "matlab", "php", "swift", "kotlin", "go", "scala", "html", "css",
    ],
    "Data & Machine Learning": [
        "machine learning", "deep learning", "nlp", "natural language processing",
        "computer vision", "data analysis", "data visualization", "data cleaning",
        "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "keras",
        "power bi", "tableau", "excel", "statistics", "regression", "classification",
        "clustering", "neural networks", "llm", "large language models",
        "generative ai", "prompt engineering", "feature engineering",
    ],
    "Web & Software": [
        "react", "node.js", "django", "flask", "rest api", "git", "github",
        "agile", "scrum", "docker", "kubernetes", "microservices",
        "software testing", "web development", "frontend", "backend", "full stack",
    ],
    "Cloud & DevOps": [
        "aws", "azure", "google cloud", "gcp", "cloud computing", "linux", "devops",
        "ci/cd", "terraform", "ansible", "jenkins",
    ],
    "Business & Analytics": [
        "project management", "business analysis", "financial modeling",
        "market research", "digital marketing", "seo", "crm", "salesforce",
        "supply chain", "accounting", "budgeting", "forecasting",
        "stakeholder management", "process improvement",
    ],
    "Soft Skills": [
        "communication", "leadership", "teamwork", "problem solving",
        "critical thinking", "time management", "adaptability",
        "presentation skills", "negotiation", "creativity", "attention to detail",
    ],
    "Languages": [
        "arabic", "english", "french", "spanish", "german",
    ],
}

ALL_SKILLS = sorted(
    {skill.lower() for group in SKILLS_TAXONOMY.values() for skill in group},
    key=len,
    reverse=True,
)

def get_all_skills():
    """Return flat list of all skills (longest-first for matching)."""
    return ALL_SKILLS