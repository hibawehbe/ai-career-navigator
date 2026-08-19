# src/app.py
import json
import tempfile
from pathlib import Path
import streamlit as st

from cv_parser import parse_cv
from matcher import JobMatcher
from skill_gap import compute_skill_gap
from roadmap_generator import generate_roadmap

# Page configuration
st.set_page_config(
    page_title="Career Navigator - Lebanon",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Beautiful CSS with standalone job cards
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* Main container */
    .main-container {
        max-width: 1200px;
        margin: 0 auto;
        padding: 1.5rem 2rem 4rem 2rem;
    }
    
    /* ===== HERO SECTION ===== */
    .hero-section {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        border-radius: 32px;
        padding: 4rem 3rem;
        margin-bottom: 3rem;
        position: relative;
        overflow: hidden;
        box-shadow: 0 20px 60px rgba(15, 12, 41, 0.3);
    }
    
    .hero-section::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -20%;
        width: 600px;
        height: 600px;
        background: radial-gradient(circle, rgba(255,255,255,0.05) 0%, transparent 70%);
        border-radius: 50%;
        animation: float 8s ease-in-out infinite;
    }
    
    .hero-section::after {
        content: '';
        position: absolute;
        bottom: -30%;
        left: -10%;
        width: 400px;
        height: 400px;
        background: radial-gradient(circle, rgba(99, 102, 241, 0.15) 0%, transparent 70%);
        border-radius: 50%;
        animation: float 10s ease-in-out infinite reverse;
    }
    
    @keyframes float {
        0%, 100% { transform: translate(0, 0); }
        50% { transform: translate(30px, -30px); }
    }
    
    .hero-content {
        position: relative;
        z-index: 2;
    }
    
    .hero-badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        padding: 0.3rem 1.2rem;
        border-radius: 100px;
        font-size: 0.7rem;
        font-weight: 600;
        color: #a5b4fc;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 1rem;
    }
    
    .hero-title {
        font-size: 4rem;
        font-weight: 800;
        color: white;
        margin: 0;
        letter-spacing: -2px;
        line-height: 1.1;
    }
    
    .hero-title span {
        background: linear-gradient(135deg, #818cf8 0%, #c084fc 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .hero-subtitle {
        font-size: 1.2rem;
        color: rgba(255, 255, 255, 0.7);
        margin: 0.5rem 0 0 0;
        font-weight: 300;
    }
    
    .hero-stats {
        display: flex;
        gap: 3rem;
        margin-top: 2rem;
    }
    
    .hero-stat {
        text-align: left;
    }
    
    .hero-stat-number {
        font-size: 2rem;
        font-weight: 700;
        color: white;
        margin: 0;
    }
    
    .hero-stat-label {
        font-size: 0.8rem;
        color: rgba(255, 255, 255, 0.5);
        margin: 0.1rem 0 0 0;
    }
    
    /* ===== UPLOAD SECTION ===== */
    .upload-section {
        background: white;
        border: 2px dashed #e5e7eb;
        border-radius: 24px;
        padding: 3.5rem;
        text-align: center;
        transition: all 0.4s ease;
        margin-bottom: 2rem;
        cursor: pointer;
        position: relative;
    }
    
    .upload-section:hover {
        border-color: #818cf8;
        background: #fafaff;
        transform: translateY(-2px);
        box-shadow: 0 12px 40px rgba(99, 102, 241, 0.08);
    }
    
    .upload-icon {
        font-size: 4rem;
        margin-bottom: 0.5rem;
        display: block;
    }
    
    .upload-text {
        font-size: 1.2rem;
        font-weight: 500;
        color: #1f2937;
        margin: 0.5rem 0 0 0;
    }
    
    .upload-hint {
        font-size: 0.9rem;
        color: #9ca3af;
        margin: 0.25rem 0 0 0;
    }
    
    /* ===== CV SUMMARY CARDS ===== */
    .summary-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin: 1.5rem 0;
    }
    
    .summary-card {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        border: 1px solid #f3f4f6;
        transition: all 0.3s ease;
        box-shadow: 0 1px 3px rgba(0,0,0,0.02);
    }
    
    .summary-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 40px rgba(0,0,0,0.06);
        border-color: #e5e7eb;
    }
    
    .summary-icon {
        font-size: 1.8rem;
        margin-bottom: 0.25rem;
        display: block;
    }
    
    .summary-value {
        font-size: 2rem;
        font-weight: 700;
        color: #1f2937;
        margin: 0;
    }
    
    .summary-label {
        font-size: 0.75rem;
        color: #9ca3af;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin: 0.25rem 0 0 0;
    }
    
    /* ===== SKILL TAGS ===== */
    .skills-container {
        background: #f9fafb;
        border-radius: 16px;
        padding: 1.25rem;
        margin: 1rem 0 0 0;
    }
    
    .skills-label {
        font-size: 0.7rem;
        font-weight: 600;
        color: #9ca3af;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin: 0 0 0.5rem 0;
    }
    
    .skill-tag {
        display: inline-block;
        background: white;
        padding: 0.3rem 1rem;
        border-radius: 100px;
        font-size: 0.8rem;
        color: #4b5563;
        margin: 0.2rem 0.3rem;
        border: 1px solid #e5e7eb;
        transition: all 0.2s ease;
    }
    
    .skill-tag:hover {
        border-color: #818cf8;
        color: #4f46e5;
        transform: scale(1.05);
    }
    
    /* ===== STANDALONE JOB CARDS ===== */
    .job-card-wrapper {
        margin-bottom: 2rem;
        padding: 0.25rem;
        background: linear-gradient(135deg, #f9fafb 0%, #ffffff 100%);
        border-radius: 24px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.04);
        transition: all 0.3s ease;
    }
    
    .job-card-wrapper:hover {
        box-shadow: 0 12px 48px rgba(0,0,0,0.10);
        transform: translateY(-4px);
    }
    
    .job-card {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid #f0f0f0;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .job-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 4px;
        height: 100%;
        background: linear-gradient(180deg, #818cf8, #c084fc);
        border-radius: 4px 0 0 4px;
    }
    
    .job-card:hover {
        border-color: #e5e7eb;
    }
    
    .job-header {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        margin-bottom: 1rem;
    }
    
    .job-left {
        flex: 1;
        padding-right: 1.5rem;
    }
    
    .job-title {
        font-size: 1.4rem;
        font-weight: 700;
        color: #1f2937;
        margin: 0;
        letter-spacing: -0.3px;
    }
    
    .job-company {
        color: #6b7280;
        font-size: 0.95rem;
        margin: 0.2rem 0 0 0;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .job-company-icon {
        font-size: 0.9rem;
    }
    
    .job-location {
        color: #9ca3af;
        font-size: 0.85rem;
        margin: 0.05rem 0 0 0;
        display: flex;
        align-items: center;
        gap: 0.3rem;
    }
    
    .job-score-section {
        text-align: center;
        min-width: 120px;
        padding: 0.75rem 1.25rem;
        background: linear-gradient(135deg, #f9fafb, #f3f4f6);
        border-radius: 16px;
        flex-shrink: 0;
    }
    
    .job-score-value {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1f2937;
        line-height: 1.2;
    }
    
    .job-score-value.high {
        color: #10b981;
    }
    
    .job-score-value.medium {
        color: #f59e0b;
    }
    
    .job-score-value.low {
        color: #ef4444;
    }
    
    .job-score-bar {
        width: 100%;
        height: 4px;
        background: #e5e7eb;
        border-radius: 4px;
        margin: 0.25rem 0;
        overflow: hidden;
    }
    
    .job-score-bar-fill {
        height: 100%;
        background: linear-gradient(90deg, #818cf8, #c084fc);
        border-radius: 4px;
        transition: width 1.5s ease;
    }
    
    .job-score-bar-fill.high {
        background: linear-gradient(90deg, #10b981, #34d399);
    }
    
    .job-score-bar-fill.medium {
        background: linear-gradient(90deg, #f59e0b, #fbbf24);
    }
    
    .job-score-bar-fill.low {
        background: linear-gradient(90deg, #ef4444, #f87171);
    }
    
    .job-score-label {
        font-size: 0.65rem;
        color: #9ca3af;
        text-transform: uppercase;
        letter-spacing: 0.3px;
        font-weight: 600;
    }
    
    .job-description {
        color: #6b7280;
        font-size: 0.9rem;
        line-height: 1.7;
        margin: 0.75rem 0 0 0;
        padding: 0.75rem 0;
        border-top: 1px solid #f3f4f6;
        border-bottom: 1px solid #f3f4f6;
    }
    
    /* Job Skills */
    .job-skills {
        margin-top: 1rem;
        padding: 0.5rem 0;
    }
    
    .job-skills-label {
        font-size: 0.7rem;
        font-weight: 600;
        color: #9ca3af;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin: 0 0 0.5rem 0;
        display: block;
    }
    
    .skill-tag-matched {
        display: inline-block;
        background: #ecfdf5;
        padding: 0.3rem 1rem;
        border-radius: 100px;
        font-size: 0.75rem;
        color: #065f46;
        margin: 0.2rem 0.3rem;
        border: 1px solid #a7f3d0;
        font-weight: 500;
        transition: all 0.2s ease;
    }
    
    .skill-tag-matched:hover {
        transform: scale(1.05);
        box-shadow: 0 2px 8px rgba(6, 95, 70, 0.1);
    }
    
    .skill-tag-missing {
        display: inline-block;
        background: #fef2f2;
        padding: 0.3rem 1rem;
        border-radius: 100px;
        font-size: 0.75rem;
        color: #991b1b;
        margin: 0.2rem 0.3rem;
        border: 1px solid #fecaca;
        transition: all 0.2s ease;
    }
    
    .skill-tag-missing:hover {
        transform: scale(1.05);
        box-shadow: 0 2px 8px rgba(153, 27, 27, 0.1);
    }
    
    .skill-tag-neutral {
        display: inline-block;
        background: #f3f4f6;
        padding: 0.3rem 1rem;
        border-radius: 100px;
        font-size: 0.75rem;
        color: #4b5563;
        margin: 0.2rem 0.3rem;
        border: 1px solid #e5e7eb;
    }
    
    .job-footer {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 1.25rem;
        padding-top: 1rem;
        border-top: 1px solid #f3f4f6;
    }
    
    /* ===== BUTTONS ===== */
    .btn-primary {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        color: white;
        border: none;
        padding: 0.6rem 1.8rem;
        border-radius: 12px;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.3s ease;
        width: 100%;
        box-shadow: 0 4px 16px rgba(79, 70, 229, 0.25);
        font-size: 0.9rem;
    }
    
    .btn-primary:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 30px rgba(79, 70, 229, 0.35);
    }
    
    /* ===== ROADMAP ===== */
    .roadmap-container {
        background: linear-gradient(135deg, #f9fafb 0%, #f3f4f6 100%);
        border-radius: 24px;
        padding: 2.5rem;
        margin-top: 2rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 20px rgba(0,0,0,0.04);
    }
    
    .roadmap-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1.5rem;
        flex-wrap: wrap;
        gap: 0.5rem;
    }
    
    .roadmap-title {
        font-size: 1.8rem;
        font-weight: 700;
        color: #1f2937;
        margin: 0;
    }
    
    .roadmap-meta {
        color: #6b7280;
        font-size: 0.9rem;
    }
    
    .roadmap-step {
        background: white;
        border-radius: 16px;
        padding: 1.25rem 1.5rem;
        margin-bottom: 0.75rem;
        border-left: 5px solid #818cf8;
        box-shadow: 0 2px 8px rgba(0,0,0,0.02);
        transition: all 0.3s ease;
    }
    
    .roadmap-step:hover {
        box-shadow: 0 8px 24px rgba(0,0,0,0.06);
        transform: translateX(4px);
    }
    
    .roadmap-step-number {
        font-size: 0.65rem;
        font-weight: 600;
        color: #818cf8;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .roadmap-step-skill {
        font-size: 1.1rem;
        font-weight: 600;
        color: #1f2937;
        margin: 0.1rem 0 0.1rem 0;
    }
    
    .roadmap-resource {
        font-size: 0.85rem;
        color: #6b7280;
        padding-left: 0.5rem;
        margin: 0.05rem 0;
    }
    
    .roadmap-resource::before {
        content: '▹ ';
        color: #818cf8;
    }
    
    /* ===== DIVIDER ===== */
    .section-divider {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #e5e7eb, transparent);
        margin: 2.5rem 0;
    }
    
    /* ===== FOOTER ===== */
    .footer {
        text-align: center;
        color: #9ca3af;
        font-size: 0.8rem;
        padding: 2rem 0 0 0;
        border-top: 1px solid #f3f4f6;
        margin-top: 3rem;
    }
    
    /* ===== RESPONSIVE ===== */
    @media (max-width: 768px) {
        .summary-grid {
            grid-template-columns: repeat(2, 1fr);
        }
        .hero-title {
            font-size: 2.2rem;
        }
        .hero-section {
            padding: 2rem 1.5rem;
        }
        .job-header {
            flex-direction: column;
        }
        .job-score-section {
            min-width: 100%;
            width: 100%;
            margin-top: 0.75rem;
        }
        .hero-stats {
            flex-direction: column;
            gap: 1rem;
        }
        .roadmap-header {
            flex-direction: column;
            align-items: flex-start;
            gap: 0.5rem;
        }
        .job-footer {
            flex-direction: column;
            gap: 0.75rem;
        }
        .job-left {
            padding-right: 0;
        }
    }
    
    /* ===== SCROLLBAR ===== */
    ::-webkit-scrollbar {
        width: 6px;
    }
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
    }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #818cf8, #c084fc);
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Load jobs
@st.cache_resource
def load_matcher():
    return JobMatcher('../data/jobs.json')

# Initialize
matcher = load_matcher()

# ----------------------------------------------------------------------------
# HERO SECTION
# ----------------------------------------------------------------------------
st.markdown(f"""
<div class="hero-section">
    <div class="hero-content">
        <div class="hero-badge">AI-Powered Career Platform</div>
        <h1 class="hero-title">Find Your <span>Dream Career</span> in Lebanon</h1>
        <p class="hero-subtitle">Intelligent job matching powered by AI to connect talent with opportunity</p>
        <div class="hero-stats">
            <div class="hero-stat">
                <p class="hero-stat-number">{len(matcher.jobs)}+</p>
                <p class="hero-stat-label">Job Opportunities</p>
            </div>
            <div class="hero-stat">
                <p class="hero-stat-number">100+</p>
                <p class="hero-stat-label">Companies</p>
            </div>
            <div class="hero-stat">
                <p class="hero-stat-number">10+</p>
                <p class="hero-stat-label">Industries</p>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# UPLOAD SECTION
# ----------------------------------------------------------------------------
uploaded_file = st.file_uploader(
    "Upload your CV",
    type=["pdf", "docx", "txt"],
    label_visibility="collapsed"
)

if not uploaded_file:
    st.markdown("""
    <div class="upload-section">
        <span class="upload-icon">📄</span>
        <p class="upload-text">Upload your CV to get matched with opportunities</p>
        <p class="upload-hint">Supported formats: PDF, DOCX, TXT</p>
    </div>
    """, unsafe_allow_html=True)

if uploaded_file:
    # Show success notification
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #ecfdf5, #d1fae5); padding: 0.75rem 1.5rem; border-radius: 12px; margin-bottom: 1.5rem; border-left: 4px solid #10b981; display: flex; align-items: center; gap: 0.75rem;">
        <span style="font-size: 1.2rem;">✓</span>
        <span style="color: #065f46; font-weight: 500;">{uploaded_file.name} uploaded successfully</span>
    </div>
    """, unsafe_allow_html=True)

    # Parse CV
    suffix = Path(uploaded_file.name).suffix.lower()
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    with st.spinner("Analyzing your profile..."):
        cv = parse_cv(tmp_path)

    # ----------------------------------------------------------------------------
    # CV SUMMARY
    # ----------------------------------------------------------------------------
    st.markdown('<div class="summary-grid">', unsafe_allow_html=True)
    
    cols = st.columns(4)
    
    with cols[0]:
        st.markdown(f"""
        <div class="summary-card">
            <span class="summary-icon">👤</span>
            <p class="summary-value">{cv.get('name', '—')}</p>
            <p class="summary-label">Name</p>
        </div>
        """, unsafe_allow_html=True)
    
    with cols[1]:
        exp = cv.get('years_experience', 0)
        exp_text = f"{exp} yrs" if exp > 0 else "—"
        st.markdown(f"""
        <div class="summary-card">
            <span class="summary-icon">💼</span>
            <p class="summary-value">{exp_text}</p>
            <p class="summary-label">Experience</p>
        </div>
        """, unsafe_allow_html=True)
    
    with cols[2]:
        st.markdown(f"""
        <div class="summary-card">
            <span class="summary-icon">🎯</span>
            <p class="summary-value">{len(cv.get('skills', []))}</p>
            <p class="summary-label">Skills</p>
        </div>
        """, unsafe_allow_html=True)
    
    with cols[3]:
        email = cv.get('email', '—')
        if email and len(email) > 16:
            email = email[:14] + "…"
        st.markdown(f"""
        <div class="summary-card">
            <span class="summary-icon">📧</span>
            <p class="summary-value" style="font-size: 1.1rem;">{email}</p>
            <p class="summary-label">Email</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

    # Skills display
    if cv.get('skills'):
        st.markdown(f"""
        <div class="skills-container">
            <p class="skills-label">Skills Detected</p>
            <div>
        """, unsafe_allow_html=True)
        
        skills_html = " ".join([f'<span class="skill-tag">{skill}</span>' for skill in cv['skills'][:20]])
        st.markdown(skills_html, unsafe_allow_html=True)
        
        st.markdown('</div></div>', unsafe_allow_html=True)

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # ----------------------------------------------------------------------------
    # JOB MATCHES - STANDALONE CARDS
    # ----------------------------------------------------------------------------
    st.markdown('<h2 style="font-weight: 700; font-size: 1.8rem; color: #1f2937; margin: 0 0 0.5rem 0;">Top Matches</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color: #6b7280; font-size: 0.95rem; margin: 0 0 1.5rem 0;">AI-matched positions based on your skills and experience</p>', unsafe_allow_html=True)

    cv_text = " ".join([cv.get("raw_text", ""), " ".join(cv.get("skills", []))])
    matches = matcher.match(cv_text, top_n=10)

    if not matches:
        st.warning("No matches found. Try uploading a different CV.")
        st.stop()

    # Display each job as a standalone card
    for match in matches:
        gap = compute_skill_gap(cv, match)
        score = match.get("match_score", 0) * 100
        
        # Determine score class
        if score >= 70:
            score_class = "high"
        elif score >= 40:
            score_class = "medium"
        else:
            score_class = "low"
        
        st.markdown(f"""
        <div class="job-card-wrapper">
            <div class="job-card">
                <div class="job-header">
                    <div class="job-left">
                        <p class="job-title">{match['title']}</p>
                        <p class="job-company">
                            <span class="job-company-icon">🏢</span> {match['company']}
                        </p>
                        <p class="job-location">
                            📍 {match['location']}
                        </p>
                    </div>
                    <div class="job-score-section">
                        <p class="job-score-value {score_class}">{score:.0f}%</p>
                        <div class="job-score-bar">
                            <div class="job-score-bar-fill {score_class}" style="width: {score:.0f}%;"></div>
                        </div>
                        <p class="job-score-label">Match Score</p>
                    </div>
                </div>
        """, unsafe_allow_html=True)
        
        # Description
        desc = match.get('description', '')[:280]
        if desc:
            st.markdown(f'<p class="job-description">{desc}…</p>', unsafe_allow_html=True)
        
        # Skills
        st.markdown(f"""
                <div class="job-skills">
                    <span class="job-skills-label">Required Skills</span>
                    <div>
        """, unsafe_allow_html=True)
        
        skills_html = []
        for skill in match.get('required_skills', [])[:12]:
            if skill.lower() in [s.lower() for s in cv.get('skills', [])]:
                skills_html.append(f'<span class="skill-tag-matched">✓ {skill}</span>')
            else:
                skills_html.append(f'<span class="skill-tag-missing">+ {skill}</span>')
        
        if skills_html:
            st.markdown(" ".join(skills_html), unsafe_allow_html=True)
        
        st.markdown("""
                    </div>
                </div>
        """, unsafe_allow_html=True)
        
        # Footer with button
        st.markdown("""
                <div class="job-footer">
        """, unsafe_allow_html=True)
        
        col_btn, col_stat = st.columns([1, 3])
        with col_btn:
            if gap['missing_skills']:
                if st.button("📚 Build Roadmap", key=f"roadmap_{match['job_id']}"):
                    st.session_state.roadmap = generate_roadmap(
                        gap['missing_skills'],
                        match['title']
                    )
                    st.session_state.job_title = match['title']
            else:
                st.markdown('<span style="color: #10b981; font-weight: 600; font-size: 0.9rem;">🎉 Full Match!</span>', unsafe_allow_html=True)
        
        with col_stat:
            st.caption(f"{gap['total_matched']} skills matched  •  {len(gap['missing_skills'])} skills to learn")
        
        st.markdown("""
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ----------------------------------------------------------------------------
    # ROADMAP
    # ----------------------------------------------------------------------------
    if "roadmap" in st.session_state:
        st.markdown('<hr class="section-divider">', unsafe_allow_html=True)
        
        roadmap = st.session_state.roadmap
        
        st.markdown(f"""
        <div class="roadmap-container">
            <div class="roadmap-header">
                <p class="roadmap-title">📚 Learning Roadmap</p>
                <p class="roadmap-meta">{st.session_state.job_title} • {roadmap['total_skills']} skills • ~{roadmap['estimated_weeks']} weeks</p>
            </div>
        """, unsafe_allow_html=True)
        
        for step in roadmap["steps"]:
            st.markdown(f"""
            <div class="roadmap-step">
                <div class="roadmap-step-number">Step {step['step']}</div>
                <div class="roadmap-step-skill">{step['skill']}</div>
            """, unsafe_allow_html=True)
            
            for resource in step["resources"]:
                st.markdown(f'<div class="roadmap-resource">{resource}</div>', unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        if st.button("Clear Roadmap"):
            del st.session_state.roadmap
            st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# FOOTER
# ----------------------------------------------------------------------------
st.markdown(f"""
<div class="footer">
    Career Navigator • Lebanon • {len(matcher.jobs)} opportunities • Built with AI
</div>
""", unsafe_allow_html=True)