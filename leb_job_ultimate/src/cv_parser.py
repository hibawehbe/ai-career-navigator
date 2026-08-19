# src/cv_parser.py
"""Extract structured data from CV files."""

import re
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

from skills_taxonomy import get_all_skills

ALL_SKILLS = get_all_skills()

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_RE = re.compile(r"(\+?\d[\d\-\s]{7,}\d)")
YEARS_EXP_RE = re.compile(r"(\d+)\+?\s*(?:years|yrs)\s*(?:of)?\s*experience", re.IGNORECASE)

EDUCATION_KEYWORDS = [
    "bachelor", "master", "phd", "b.s.", "m.s.", "bsc", "msc", "b.a.", "m.a.",
    "university", "college", "degree", "institute",
]

def extract_text(filepath: str) -> str:
    """Extract raw text from PDF, DOCX, or TXT."""
    path = Path(filepath)
    suffix = path.suffix.lower()
    
    if suffix == ".pdf":
        return _extract_pdf(filepath)
    elif suffix == ".docx":
        return _extract_docx(filepath)
    elif suffix in (".txt", ".md"):
        return path.read_text(encoding="utf-8", errors="ignore")
    else:
        raise ValueError(f"Unsupported file: {suffix}")

def _extract_pdf(filepath: str) -> str:
    import pdfplumber
    text = []
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text.append(page.extract_text())
    return "\n".join(text)

def _extract_docx(filepath: str) -> str:
    import docx
    doc = docx.Document(filepath)
    return "\n".join(p.text for p in doc.paragraphs)

def extract_skills(text: str) -> List[str]:
    """Extract skills using taxonomy matching."""
    text_lower = text.lower()
    found = []
    for skill in ALL_SKILLS:
        pattern = r"(?<![a-zA-Z0-9])" + re.escape(skill) + r"(?![a-zA-Z0-9])"
        if re.search(pattern, text_lower):
            found.append(skill)
    return sorted(set(found))

def extract_name(text: str) -> str:
    """Extract name from CV."""
    for line in text.split('\n'):
        line = line.strip()
        if line and len(line.split()) <= 5 and not EMAIL_RE.search(line):
            if not any(x in line.lower() for x in ['summary', 'objective', 'profile', 'cv', 'curriculum']):
                return line
    return None

def extract_email(text: str) -> Optional[str]:
    match = EMAIL_RE.search(text)
    return match.group(0) if match else None

def extract_phone(text: str) -> Optional[str]:
    match = PHONE_RE.search(text)
    return match.group(0).strip() if match else None

def extract_experience_years(text: str) -> int:
    """Extract total years of experience."""
    match = YEARS_EXP_RE.search(text)
    if match:
        return int(match.group(1))
    
    # Try to count from date ranges
    exp_entries = re.findall(r'(\d{4})\s*-\s*(\d{4}|present|current)', text.lower())
    if exp_entries:
        total = 0
        for start, end in exp_entries:
            try:
                start_year = int(start)
                if end in ['present', 'current']:
                    end_year = datetime.now().year
                else:
                    end_year = int(end)
                if 1900 < start_year < end_year <= datetime.now().year + 1:
                    total += (end_year - start_year)
            except:
                continue
        if total > 0:
            return total
    return 0

def extract_education(text: str) -> List[str]:
    """Extract education entries."""
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    edu_lines = []
    for line in lines:
        if any(kw in line.lower() for kw in EDUCATION_KEYWORDS):
            edu_lines.append(line[:200])
    return edu_lines[:3]

def parse_cv(filepath: str) -> Dict:
    """Main entry point - parse CV and return structured data."""
    text = extract_text(filepath)
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "years_experience": extract_experience_years(text),
        "education": extract_education(text),
        "skills": extract_skills(text),
        "raw_text": text,
        "word_count": len(text.split()),
        "skill_count": len(extract_skills(text))
    }

def parse_cv_from_text(text: str) -> Dict:
    """Parse CV from already-extracted text."""
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "years_experience": extract_experience_years(text),
        "education": extract_education(text),
        "skills": extract_skills(text),
        "raw_text": text,
        "word_count": len(text.split()),
        "skill_count": len(extract_skills(text))
    }