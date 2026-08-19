# generate_jobs.py
import json
import random
from datetime import datetime, timedelta

def generate_1000_jobs():
    """Generate 1000+ realistic Lebanese job postings"""
    
    companies = [
        'BankMed', 'BLOM Bank', 'Bank Audi', 'Byblos Bank', 'Fransabank',
        'Murex', 'Berytech', 'InfoPro', 'NETsolutions', 'Digital Beirut',
        'Touch Lebanon', 'Alfa Telecom', 'Ogero',
        'UNICEF Lebanon', 'UNDP Lebanon', 'World Bank Lebanon', 'UNHCR Lebanon',
        'Red Cross Lebanon', 'Lebanese Red Cross',
        'AUBMC', 'LAU Medical Center', 'Bellevue Medical Center',
        'American University of Beirut', 'LAU', 'Balamand University',
        'Intercontinental Hotels', 'Le Gray Hotel',
        'MTV Lebanon', 'LBCI', 'Al-Jadeed',
        'Indevco Group', 'Middle East Airlines',
        'ABC Group', 'Spinneys', 'Monoprix',
        'Solidere', 'Beirut Real Estate',
        'PwC Lebanon', 'Deloitte Lebanon', 'EY Lebanon', 'KPMG Lebanon',
        'Anghami', 'Grmjo', 'Toters', 'Mawaeed'
    ]
    
    titles = [
        'Software Engineer', 'Senior Software Engineer', 'Full Stack Developer',
        'Frontend Developer', 'Backend Developer', 'Mobile Developer',
        'iOS Developer', 'Android Developer', 'DevOps Engineer',
        'Data Scientist', 'Data Analyst', 'Machine Learning Engineer',
        'AI Engineer', 'NLP Engineer', 'Cloud Architect',
        'Security Engineer', 'Network Administrator', 'QA Engineer',
        'Business Analyst', 'Project Manager', 'Product Manager',
        'Financial Analyst', 'Investment Analyst', 'Risk Analyst',
        'Accountant', 'Auditor', 'Compliance Officer',
        'Marketing Manager', 'Digital Marketing Specialist', 'SEO Specialist',
        'Content Writer', 'Social Media Manager', 'Brand Manager',
        'Sales Executive', 'Account Manager', 'Business Development Manager',
        'HR Manager', 'Talent Acquisition Specialist',
        'Civil Engineer', 'Mechanical Engineer', 'Electrical Engineer',
        'Program Manager', 'Project Coordinator',
        'Journalist', 'Editor', 'Graphic Designer', 'UX/UI Designer'
    ]
    
    skills_pool = [
        'Python', 'Java', 'JavaScript', 'C++', 'C#', 'SQL',
        'React', 'Angular', 'Vue.js', 'Node.js', 'Django', 'Flask',
        'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins',
        'Git', 'Linux', 'Bash',
        'Machine Learning', 'Deep Learning', 'NLP', 'Computer Vision',
        'Data Science', 'Data Analysis', 'TensorFlow', 'PyTorch',
        'Scikit-learn', 'Pandas', 'NumPy', 'Power BI', 'Tableau',
        'HTML', 'CSS', 'Bootstrap', 'Figma',
        'English', 'Arabic', 'French',
        'Project Management', 'Leadership', 'Communication', 'Problem Solving',
        'Teamwork', 'Critical Thinking', 'Time Management',
        'Financial Analysis', 'Risk Assessment', 'Strategic Planning',
        'Business Development', 'Sales', 'Negotiation'
    ]
    
    locations = [
        'Beirut', 'Sin el Fil', 'Hazmieh', 'Baabda', 'Jbeil', 'Byblos',
        'Jounieh', 'Kaslik', 'Zouk Mosbeh', 'Achrafieh', 'Hamra', 'Verdun',
        'Mar Mikhael', 'Gemmayzeh', 'Badaro', 'Tripoli', 'Sidon', 'Tyre',
        'Zahle', 'Nabatieh', 'Baalbek', 'Aley', 'Batroun'
    ]
    
    jobs = []
    for i in range(1000):
        num_skills = random.randint(4, 10)
        job_skills = random.sample(skills_pool, num_skills)
        title = random.choice(titles)
        company = random.choice(companies)
        location = random.choice(locations)
        
        description = f"""
We are looking for a {title} to join our team in {location}. 

{company} is a leading organization in Lebanon dedicated to excellence.

Key Responsibilities:
- Lead and manage projects effectively
- Collaborate with cross-functional teams
- Develop solutions using {', '.join(job_skills[:3])}
- Drive continuous improvement and innovation

Required Skills:
{chr(10).join(['- ' + skill for skill in job_skills[:5]])}

Requirements:
- {random.choice(['Bachelor\'s', 'Master\'s'])} degree
- {random.choice(['1-3', '3-5', '5-7'])} years of experience
- Strong {random.choice(['communication', 'analytical', 'problem-solving'])} skills
"""
        
        job = {
            'job_id': i + 1,
            'title': title,
            'company': company,
            'location': location,
            'description': description.strip(),
            'required_skills': job_skills,
            'experience_level': random.choice(['Entry', 'Mid', 'Senior', 'Manager']),
            'salary': random.choice(['< 800 USD', '800-1200 USD', '1200-2000 USD', '2000-3500 USD', '> 3500 USD']),
            'posted_date': (datetime.now() - timedelta(days=random.randint(1, 45))).strftime('%Y-%m-%d'),
            'employment_type': random.choice(['Full Time', 'Part Time', 'Contract']),
            'industry': random.choice(['Technology', 'Finance', 'NGO', 'Healthcare', 'Education', 'Retail'])
        }
        jobs.append(job)
    
    # Create data folder if it doesn't exist
    import os
    os.makedirs('data', exist_ok=True)
    
    with open('data/jobs.json', 'w', encoding='utf-8') as f:
        json.dump(jobs, f, ensure_ascii=False, indent=2)
    
    print(f"✅ Generated {len(jobs)} Lebanese jobs")
    print(f"💾 Saved to: data/jobs.json")
    return jobs

if __name__ == "__main__":
    generate_1000_jobs()