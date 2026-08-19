# src/matcher.py
import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

class JobMatcher:
    def __init__(self, jobs_file='../data/jobs.json'):  # ← FIXED: added ../
        with open(jobs_file, 'r', encoding='utf-8') as f:
            self.jobs = json.load(f)
        
        print("Loading neural embedding model...")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        print("✅ Model loaded!")
        
        self.job_embeddings = self._create_embeddings()
        print(f"✅ Created embeddings for {len(self.job_embeddings)} jobs")
    
    def _create_embeddings(self):
        job_texts = []
        for job in self.jobs:
            text = " ".join([
                job.get('title', ''),
                job.get('description', '')[:500],
                ' '.join(job.get('required_skills', []))
            ])
            job_texts.append(text)
        return self.model.encode(job_texts)
    
    def match(self, cv_text: str, top_n: int = 10):
        cv_embedding = self.model.encode([cv_text])
        similarities = cosine_similarity(cv_embedding, self.job_embeddings)[0]
        
        top_indices = np.argsort(similarities)[-top_n:][::-1]
        matches = []
        for idx in top_indices:
            job = self.jobs[idx].copy()
            job['match_score'] = float(similarities[idx])
            matches.append(job)
        
        return matches