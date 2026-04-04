import streamlit as st
import time

st.set_page_config(page_title="Garima Garg | Portfolio", page_icon="G", layout="wide")

# --- Premium CSS ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

* {font-family: 'Inter', sans-serif;}
.main {background: linear-gradient(180deg, #0a0a0f 0%, #0d1117 50%, #0a0a0f 100%);}

/* Animated gradient name */
.hero-name {
    font-size: 56px; font-weight: 900; letter-spacing: -2px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #667eea 75%, #764ba2 100%);
    background-size: 200% 200%;
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    animation: gradient-shift 4s ease infinite;
    margin-bottom: 0; line-height: 1.1;
}
@keyframes gradient-shift {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

.hero-tagline {
    font-size: 20px; color: #8b949e; font-weight: 300;
    letter-spacing: 3px; text-transform: uppercase; margin-top: 8px;
}

.hero-links a {
    color: #c9d1d9 !important; text-decoration: none !important;
    padding: 8px 20px; border: 1px solid #30363d; border-radius: 25px;
    margin-right: 10px; font-size: 14px; transition: all 0.3s ease;
    display: inline-block; margin-top: 15px;
}
.hero-links a:hover {
    border-color: #667eea; color: #667eea !important;
    box-shadow: 0 0 15px rgba(102,126,234,0.3);
}

/* Glowing section headers */
.glow-header {
    font-size: 14px; font-weight: 600; letter-spacing: 4px;
    text-transform: uppercase; color: #667eea; margin-top: 40px;
    margin-bottom: 20px;
}
.glow-header::before {
    content: ''; display: inline-block; width: 30px; height: 2px;
    background: #667eea; margin-right: 12px; vertical-align: middle;
}

/* Metric cards with glow */
.glow-card {
    background: linear-gradient(145deg, #161b22 0%, #1a1f2e 100%);
    border: 1px solid #21262d; border-radius: 16px; padding: 24px;
    text-align: center; position: relative; overflow: hidden;
    transition: all 0.3s ease;
}
.glow-card:hover {
    border-color: #667eea;
    box-shadow: 0 0 30px rgba(102,126,234,0.15);
    transform: translateY(-2px);
}
.glow-card .number {
    font-size: 36px; font-weight: 900;
    background: linear-gradient(135deg, #667eea, #764ba2);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.glow-card .label {
    font-size: 12px; color: #6e7681; margin-top: 4px;
    letter-spacing: 1px; text-transform: uppercase;
}

/* Skill pills */
.skill-pill {
    display: inline-block; padding: 6px 16px; margin: 4px;
    border-radius: 25px; font-size: 13px; font-weight: 500;
    border: 1px solid transparent; transition: all 0.3s ease;
}
.skill-pill:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
}
.pill-blue {background: rgba(102,126,234,0.15); color: #667eea; border-color: rgba(102,126,234,0.3);}
.pill-purple {background: rgba(118,75,162,0.15); color: #a78bfa; border-color: rgba(118,75,162,0.3);}
.pill-pink {background: rgba(240,147,251,0.15); color: #f093fb; border-color: rgba(240,147,251,0.3);}
.pill-green {background: rgba(52,211,153,0.15); color: #34d399; border-color: rgba(52,211,153,0.3);}
.pill-amber {background: rgba(251,191,36,0.15); color: #fbbf24; border-color: rgba(251,191,36,0.3);}

/* Experience timeline */
.timeline-item {
    border-left: 2px solid #667eea; padding-left: 24px;
    margin-left: 10px; margin-bottom: 30px; position: relative;
}
.timeline-item::before {
    content: ''; position: absolute; left: -7px; top: 0;
    width: 12px; height: 12px; border-radius: 50%;
    background: #667eea; box-shadow: 0 0 10px rgba(102,126,234,0.5);
}
.timeline-role {font-size: 18px; font-weight: 700; color: #ffffff;}
.timeline-company {font-size: 15px; color: #667eea; font-weight: 500;}
.timeline-date {font-size: 13px; color: #6e7681; margin-top: 2px;}
.timeline-bullets {color: #c9d1d9; font-size: 14px; line-height: 1.8; margin-top: 10px;}

/* Project cards premium */
.project-card-v2 {
    background: linear-gradient(145deg, #161b22 0%, #1c2130 100%);
    border: 1px solid #21262d; border-radius: 16px;
    padding: 28px; margin: 8px 0; min-height: 280px;
    transition: all 0.4s ease; position: relative; overflow: hidden;
}
.project-card-v2::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0;
    height: 3px; background: linear-gradient(90deg, #667eea, #764ba2, #f093fb);
    opacity: 0; transition: opacity 0.3s ease;
}
.project-card-v2:hover {
    border-color: #667eea;
    box-shadow: 0 8px 30px rgba(102,126,234,0.12);
    transform: translateY(-4px);
}
.project-card-v2:hover::before {opacity: 1;}
.project-card-v2 h4 {color: #ffffff; margin: 0 0 8px 0; font-size: 17px; font-weight: 700;}
.project-card-v2 .tech-line {color: #667eea; font-size: 12px; letter-spacing: 0.5px; margin-bottom: 12px;}
.project-card-v2 .desc {color: #8b949e; font-size: 14px; line-height: 1.6;}
.project-card-v2 a {
    color: #667eea !important; text-decoration: none !important;
    font-size: 13px; font-weight: 600; display: inline-block; margin-top: 14px;
    transition: all 0.2s;
}
.project-card-v2 a:hover {color: #f093fb !important; letter-spacing: 0.5px;}

/* Cert items */
.cert-item {
    display: flex; align-items: center; padding: 12px 0;
    border-bottom: 1px solid #161b22; color: #c9d1d9; font-size: 14px;
}
.cert-dot {
    width: 8px; height: 8px; border-radius: 50%; margin-right: 14px;
    background: linear-gradient(135deg, #667eea, #764ba2); flex-shrink: 0;
}

/* Footer */
.premium-footer {
    text-align: center; padding: 40px 20px; margin-top: 40px;
    border-top: 1px solid #21262d;
}
.premium-footer p {color: #6e7681; font-size: 13px;}
.premium-footer a {
    color: #667eea !important; text-decoration: none !important;
    margin: 0 15px; font-weight: 500; transition: color 0.2s;
}
.premium-footer a:hover {color: #f093fb !important;}

/* Hide streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* ====== MOBILE RESPONSIVE ====== */
@media (max-width: 768px) {
    .hero-name {font-size: 32px !important; letter-spacing: -1px;}
    .hero-tagline {font-size: 13px !important; letter-spacing: 1.5px;}
    .hero-links a {
        padding: 6px 14px; font-size: 12px; margin-right: 5px;
        margin-bottom: 6px;
    }
    .glow-card {padding: 16px;}
    .glow-card .number {font-size: 24px;}
    .glow-card .label {font-size: 10px;}
    .glow-header {font-size: 12px; letter-spacing: 3px; margin-top: 25px;}
    .skill-pill {padding: 4px 10px; font-size: 11px; margin: 3px;}
    .timeline-item {padding-left: 16px; margin-left: 5px;}
    .timeline-role {font-size: 15px;}
    .timeline-company {font-size: 13px;}
    .timeline-bullets {font-size: 13px; line-height: 1.7;}
    .project-card-v2 {padding: 18px; min-height: auto;}
    .project-card-v2 h4 {font-size: 15px;}
    .project-card-v2 .desc {font-size: 13px;}
    .cert-item {font-size: 13px; padding: 10px 0;}
    .premium-footer p {font-size: 12px !important;}

    /* Stack Streamlit columns on mobile */
    [data-testid="column"] {
        width: 100% !important; flex: 100% !important;
        min-width: 100% !important;
    }
    /* Education card mobile */
    .glow-card div[style*="display:flex"] {
        flex-direction: column !important;
    }
    .glow-card div[style*="text-align:right"] {
        text-align: left !important; margin-top: 12px;
    }
}

@media (max-width: 480px) {
    .hero-name {font-size: 26px !important;}
    .hero-tagline {font-size: 11px !important;}
    .glow-card .number {font-size: 20px;}
    .skill-pill {padding: 3px 8px; font-size: 10px;}
}
</style>
""", unsafe_allow_html=True)


# ======================== HERO ========================
st.markdown("")
st.markdown("")
col1, col2 = st.columns([3, 1])

with col1:
    st.markdown('<p class="hero-name">Garima Garg</p>', unsafe_allow_html=True)
    st.markdown('<p class="hero-tagline">Data Analyst &bull; BI Engineer &bull; AI/ML</p>', unsafe_allow_html=True)
    st.markdown("""
    <div class="hero-links">
        <a href="mailto:garimagarg176@gmail.com">garimagarg176@gmail.com</a>
        <a href="https://linkedin.com/in/garima-garg-profile" target="_blank">LinkedIn</a>
        <a href="https://github.com/Radhika0806" target="_blank">GitHub</a>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="glow-card" style="margin-bottom:10px;">
        <div class="number">88.5%</div>
        <div class="label">B.Tech CS &bull; Data Science</div>
    </div>
    <div class="glow-card">
        <div class="number">#4</div>
        <div class="label">Department Rank</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("")
st.markdown("")

# ======================== METRICS ========================
m1, m2, m3, m4 = st.columns(4)
metrics = [
    ("2M+", "Records Analyzed"),
    ("313+", "Strategies Tested"),
    ("6+", "Deployed Projects"),
    ("92%", "Best Model Accuracy"),
]
for col, (num, label) in zip([m1, m2, m3, m4], metrics):
    with col:
        st.markdown(f'<div class="glow-card"><div class="number">{num}</div><div class="label">{label}</div></div>', unsafe_allow_html=True)

st.markdown("")
st.markdown("")

# ======================== ABOUT ========================
st.markdown('<p class="glow-header">About</p>', unsafe_allow_html=True)
st.markdown("""
<p style="color:#c9d1d9; font-size:16px; line-height:1.8; max-width:800px;">
I turn raw data into business decisions. Currently at <b style="color:#667eea;">Primetrade.ai</b>
analyzing 2M+ market records and building automated reporting systems.
I build Power BI dashboards, write complex SQL, design data models, and deploy
ML-powered applications -- all the way from messy data to production-ready insights.
</p>
""", unsafe_allow_html=True)

st.markdown("")

# ======================== SKILLS ========================
st.markdown('<p class="glow-header">Skills</p>', unsafe_allow_html=True)

skill_groups = [
    ("pill-blue", ["Python", "SQL", "DAX", "Java"]),
    ("pill-purple", ["Power BI", "Power Query", "Excel", "Streamlit", "Matplotlib", "Seaborn"]),
    ("pill-green", ["Data Modeling", "Data Warehousing", "ETL", "Data Quality", "API Integrations"]),
    ("pill-pink", ["Scikit-Learn", "PyTorch", "NLP", "RAG", "SHAP", "HuggingFace", "Deep Learning"]),
    ("pill-amber", ["GitHub", "Jupyter", "Google Colab", "Flask", "REST APIs"]),
]

all_pills = ""
for cls, items in skill_groups:
    for item in items:
        all_pills += f'<span class="skill-pill {cls}">{item}</span>'
st.markdown(all_pills, unsafe_allow_html=True)

st.markdown("")
st.markdown("")

# ======================== EXPERIENCE ========================
st.markdown('<p class="glow-header">Experience</p>', unsafe_allow_html=True)

st.markdown("""
<div class="timeline-item">
    <div class="timeline-company">Primetrade.ai</div>
    <div class="timeline-role">AI / Data Analytics Intern</div>
    <div class="timeline-date">Mar 2026 -- Present</div>
    <div class="timeline-bullets">
        &bull; Analyzing large-scale crypto market datasets (~2M+ records) to identify trading patterns and actionable insights<br>
        &bull; Developed and backtested 313+ trading strategies, evaluating KPIs -- ROI, win rate, drawdown, profit %<br>
        &bull; Built automated reporting dashboards connecting ML outputs and performance metrics (Python + Streamlit)<br>
        &bull; Performed data quality checks on market feeds, identified anomalies, ensured accuracy and consistency<br>
        &bull; Automated recurring analysis with Python scripting, optimized data pipelines for faster data availability
    </div>
</div>

<div class="timeline-item">
    <div class="timeline-company">Doneship Technologies</div>
    <div class="timeline-role">Technology & Management Intern</div>
    <div class="timeline-date">June 2023 -- Sep 2023</div>
    <div class="timeline-bullets">
        &bull; Led 5-member team to collect, clean, and analyze 1,000+ property records via web scraping<br>
        &bull; Built predictive model (81% accuracy) deployed as Flask interactive dashboard<br>
        &bull; Collaborated with stakeholders to deliver actionable insights through clear visualizations
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("")

# ======================== PROJECTS ========================
st.markdown('<p class="glow-header">Projects</p>', unsafe_allow_html=True)

projects = [
    {
        "title": "HR Analytics BI Dashboard",
        "tech": "POWER BI  /  DAX  /  POWER QUERY  /  DATA MODELING",
        "desc": "Interactive Power BI dashboard analyzing employee attrition, demographics, salary trends, and satisfaction KPIs. Scalable data models with DAX measures connecting multiple sources.",
        "link": "https://github.com/Radhika0806/HR-Analytics-PowerBI-Dashboard",
    },
    {
        "title": "Customer Churn Prediction",
        "tech": "PYTHON  /  SQL  /  SCIKIT-LEARN  /  SHAP  /  STREAMLIT",
        "desc": "Analyzed 10K+ bank records with SQL and data quality checks. Classification model (ROC-AUC 0.85) with SHAP explainability deployed as real-time Streamlit dashboard.",
        "link": "https://github.com/Radhika0806/Customer-Churn-Prediction",
    },
    {
        "title": "Sentiment Analysis & Reporting",
        "tech": "PYTHON  /  NLP  /  TF-IDF  /  NLTK  /  STREAMLIT",
        "desc": "Sentiment classifier (92% accuracy) on 74K+ tweets. Aspect-based analysis per sentence. Automated batch reporting with CSV export for stakeholders.",
        "link": "https://github.com/Radhika0806/Sentiment-Analysis",
    },
    {
        "title": "Legal Doc Summarizer + RAG",
        "tech": "PYTHON  /  BART  /  RAG  /  CHROMADB  /  STREAMLIT",
        "desc": "Fine-tuned BART for legal summarization. RAG pipeline indexing 100+ judgements into ChromaDB for semantic Q&A. Dual-tab Streamlit deployment.",
        "link": "https://github.com/Radhika0806/Legal-Document-Summarization",
    },
    {
        "title": "Car Price NLP Chatbot",
        "tech": "PYTHON  /  SCIKIT-LEARN  /  FLASK  /  STREAMLIT",
        "desc": "Random Forest model (R-squared 0.95+) with NLP chatbot for natural language price queries using fuzzy matching and regex extraction.",
        "link": "https://github.com/Radhika0806/DANLC-ANP-C8631-Garima",
    },
    {
        "title": "License Plate Detection",
        "tech": "PYTHON  /  YOLOV8  /  OPENCV  /  STREAMLIT",
        "desc": "YOLOv8 model (mAP 94%+) with real-time inference for license plate recognition. Streamlit interface for image and video processing.",
        "link": "https://github.com/Radhika0806/Object-Detection-using-YOLO",
    },
]

for i in range(0, len(projects), 2):
    cols = st.columns(2)
    for j, col in enumerate(cols):
        if i + j < len(projects):
            p = projects[i + j]
            with col:
                st.markdown(f"""
                <div class="project-card-v2">
                    <h4>{p['title']}</h4>
                    <div class="tech-line">{p['tech']}</div>
                    <div class="desc">{p['desc']}</div>
                    <a href="{p['link']}" target="_blank">View on GitHub &#8594;</a>
                </div>
                """, unsafe_allow_html=True)

st.markdown("")
st.markdown("")

# ======================== CERTIFICATIONS ========================
st.markdown('<p class="glow-header">Certifications</p>', unsafe_allow_html=True)

certs = [
    "Data Analytics & Communication Training -- Anudip Foundation (Python, SQL, Analytics)",
    "Foundations of AI Internship (4 weeks) -- Microsoft, AICTE, Edunet Foundation",
    "Introduction to Large Language Models -- IIT-Madras (NPTEL/Swayam)",
    "AI Tools Workshop -- Be10x",
]
for c in certs:
    st.markdown(f'<div class="cert-item"><div class="cert-dot"></div>{c}</div>', unsafe_allow_html=True)

st.markdown("")

# ======================== EDUCATION ========================
st.markdown('<p class="glow-header">Education</p>', unsafe_allow_html=True)

st.markdown("""
<div class="glow-card" style="text-align:left; padding:28px;">
    <div style="display:flex; justify-content:space-between; align-items:center;">
        <div>
            <div style="font-size:18px; font-weight:700; color:#fff;">DPG Institute of Technology and Management</div>
            <div style="font-size:14px; color:#8b949e; margin-top:4px;">B.Tech in Computer Science (Specialization in Data Science)</div>
            <div style="font-size:13px; color:#6e7681; margin-top:8px;">
                Coursework: Data Analysis, Data Modeling, DBMS, ML, Deep Learning, NLP, GenAI & LLMs
            </div>
        </div>
        <div style="text-align:right;">
            <div class="number" style="font-size:28px;">88.5%</div>
            <div style="font-size:12px; color:#6e7681;">Aug 2021 -- July 2025</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("")
st.markdown("")

# ======================== FOOTER ========================
st.markdown("""
<div class="premium-footer">
    <p style="font-size:15px; color:#c9d1d9;">Let's build something great together.</p>
    <p>
        <a href="mailto:garimagarg176@gmail.com">Email</a>
        <a href="https://linkedin.com/in/garima-garg-profile" target="_blank">LinkedIn</a>
        <a href="https://github.com/Radhika0806" target="_blank">GitHub</a>
    </p>
    <p style="margin-top:20px; font-size:11px; color:#30363d;">Built with Streamlit</p>
</div>
""", unsafe_allow_html=True)
