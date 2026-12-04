# 🧭 AI Career Navigator - Lebanon

An AI-powered job matching system for Lebanese job seekers.

## Features

- **CV Parsing** - Extracts name, skills, experience, education
- **Neural Job Matching** - Uses Sentence Transformers for semantic understanding
- **Skill Gap Analysis** - Shows what skills you're missing
- **Learning Roadmap** - Creates personalized learning plans
- **1000+ Jobs** - Realistic Lebanese job postings

## How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Generate jobs (if data/jobs.json doesn't exist)
python generate_jobs.py

# Run the app
cd src
streamlit run app.py
