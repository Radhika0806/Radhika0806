import streamlit as st

st.set_page_config(page_title="Garima Garg | Portfolio", page_icon="G", layout="wide")

# --- Custom CSS ---
st.markdown("""
<style>
    .main {background-color: #0e1117;}
    .big-name {font-size: 42px; font-weight: 800; color: #ffffff; margin-bottom: 0;}
    .tagline {font-size: 18px; color: #b0b0b0; margin-top: 0;}
    .section-header {font-size: 24px; font-weight: 700; color: #58a6ff; margin-top: 30px; border-bottom: 2px solid #58a6ff; padding-bottom: 5px;}
    .skill-tag {display: inline-block; background: #1a1a2e; color: #58a6ff; padding: 5px 14px; border-radius: 20px; margin: 4px; font-size: 14px; border: 1px solid #58a6ff;}
    .project-card {background: #161b22; border: 1px solid #30363d; border-radius: 10px; padding: 20px; margin: 10px 0;}
    .metric-box {background: #161b22; border-radius: 10px; padding: 15px; text-align: center; border: 1px solid #30363d;}
    .metric-num {font-size: 28px; font-weight: 800; color: #58a6ff;}
    .metric-label {font-size: 13px; color: #8b949e;}
    a {color: #58a6ff !important;}
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
col1, col2 = st.columns([2, 1])
with col1:
    st.markdown('<p class="big-name">Garima Garg</p>', unsafe_allow_html=True)
    st.markdown('<p class="tagline">Data Analyst | BI Engineer | AI/ML Practitioner</p>', unsafe_allow_html=True)
    st.markdown("""
    **Email:** garimagarg176@gmail.com | **Phone:** +91 8683812258
    [LinkedIn](https://linkedin.com/in/garima-garg-profile) | [GitHub](https://github.com/Radhika0806)
    """)

with col2:
    st.markdown('<div class="metric-box"><div class="metric-num">88.5%</div><div class="metric-label">B.Tech CS (Data Science)</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="metric-box" style="margin-top:8px;"><div class="metric-num">Rank 4</div><div class="metric-label">Dept. Rank (Consecutive)</div></div>', unsafe_allow_html=True)

st.divider()

# --- SUMMARY ---
st.markdown('<p class="section-header">About Me</p>', unsafe_allow_html=True)
st.write("""
Data Analyst and BI Engineer with hands-on experience in building Power BI dashboards,
writing complex SQL queries, designing data models, and deploying ML-powered applications.
Currently interning at **Primetrade.ai** analyzing 2M+ records and building automated reporting systems.
I specialize in turning raw data into actionable insights and clear visualizations for stakeholders.
""")

# --- METRICS ---
m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown('<div class="metric-box"><div class="metric-num">2M+</div><div class="metric-label">Records Analyzed</div></div>', unsafe_allow_html=True)
with m2:
    st.markdown('<div class="metric-box"><div class="metric-num">313+</div><div class="metric-label">Strategies Tested</div></div>', unsafe_allow_html=True)
with m3:
    st.markdown('<div class="metric-box"><div class="metric-num">6+</div><div class="metric-label">Deployed Projects</div></div>', unsafe_allow_html=True)
with m4:
    st.markdown('<div class="metric-box"><div class="metric-num">92%</div><div class="metric-label">Best Model Accuracy</div></div>', unsafe_allow_html=True)

st.divider()

# --- SKILLS ---
st.markdown('<p class="section-header">Technical Skills</p>', unsafe_allow_html=True)

skills = {
    "Languages": ["Python", "SQL", "DAX", "Java"],
    "BI & Visualization": ["Power BI", "Power Query", "DAX", "Excel", "Matplotlib", "Seaborn", "Streamlit"],
    "Data Engineering": ["Data Modeling", "Data Warehousing", "ETL Pipelines", "Data Quality", "API Integrations"],
    "ML & AI": ["Scikit-Learn", "PyTorch", "NLP", "RAG", "SHAP", "HuggingFace Transformers", "Deep Learning"],
    "Tools": ["GitHub", "Jupyter", "Google Colab", "Flask", "Streamlit"],
}

for category, items in skills.items():
    tags = " ".join([f'<span class="skill-tag">{s}</span>' for s in items])
    st.markdown(f"**{category}**", unsafe_allow_html=True)
    st.markdown(tags, unsafe_allow_html=True)

st.divider()

# --- EXPERIENCE ---
st.markdown('<p class="section-header">Experience</p>', unsafe_allow_html=True)

with st.container():
    st.markdown("#### Primetrade.ai | AI / Data Analytics Intern")
    st.caption("Mar 2026 -- Present")
    st.write("""
    - Analyzing large-scale crypto market datasets (~2M+ records) to identify trading patterns and actionable insights
    - Developed and backtested 313+ trading strategies, evaluating KPIs (ROI, win rate, drawdown)
    - Built automated reporting dashboards connecting ML outputs and performance metrics using Python and Streamlit
    - Performed data quality checks on market data, identified anomalies, ensured accuracy and consistency
    - Automated recurring analysis processes using Python scripting to optimize data pipelines
    """)

with st.container():
    st.markdown("#### Doneship Technologies | Technology & Management Intern")
    st.caption("June 2023 -- Sep 2023")
    st.write("""
    - Led 5-member team to collect, clean, and analyze 1,000+ property records via web scraping
    - Built predictive model (81% accuracy) and deployed as Flask interactive dashboard
    - Collaborated with stakeholders to deliver actionable insights through visualizations
    """)

st.divider()

# --- PROJECTS ---
st.markdown('<p class="section-header">Projects</p>', unsafe_allow_html=True)

projects = [
    {
        "title": "HR Analytics BI Dashboard",
        "tech": "Power BI, DAX, Power Query, Data Modeling, Excel",
        "desc": "Interactive Power BI dashboard analyzing employee attrition, workforce demographics, salary trends, and job satisfaction KPIs. Built scalable data models connecting multiple data sources with DAX calculated measures.",
        "link": "https://github.com/Radhika0806/HR-Analytics-PowerBI-Dashboard",
    },
    {
        "title": "Customer Churn Analysis & Prediction",
        "tech": "Python, SQL, Scikit-learn, SHAP, Streamlit",
        "desc": "Analyzed 10,000+ bank records with SQL queries and data quality checks. Built classification model (ROC-AUC 0.85) with SHAP explainability. Deployed as interactive Streamlit dashboard with real-time predictions.",
        "link": "https://github.com/Radhika0806/Customer-Churn-Prediction",
    },
    {
        "title": "Sentiment Analysis & Automated Reporting",
        "tech": "Python, NLP, TF-IDF, NLTK, Streamlit",
        "desc": "Built NLP sentiment classifier (92% accuracy) on 74K+ Twitter records. Added aspect-based analysis and automated batch reporting pipeline with CSV export for business stakeholders.",
        "link": "https://github.com/Radhika0806/Sentiment-Analysis",
    },
    {
        "title": "Legal Document Summarization with RAG",
        "tech": "Python, BART, RAG, ChromaDB, Streamlit",
        "desc": "Fine-tuned BART for legal text summarization. Built RAG pipeline indexing 100+ court judgements into ChromaDB for semantic Q&A. Deployed dual-tab Streamlit app for summarization and intelligent search.",
        "link": "https://github.com/Radhika0806/Legal-Document-Summarization",
    },
    {
        "title": "Used Car Price Analytics + NLP Chatbot",
        "tech": "Python, Scikit-learn, Flask, Streamlit",
        "desc": "Random Forest model (R-squared 0.95+) for car price prediction. Built NLP chatbot for natural language price queries with fuzzy matching and regex entity extraction.",
        "link": "https://github.com/Radhika0806/DANLC-ANP-C8631-Garima",
    },
    {
        "title": "License Plate Detection",
        "tech": "Python, YOLOv8, OpenCV, Streamlit",
        "desc": "YOLOv8 object detection model (mAP 94%+) with real-time inference for license plate recognition. Streamlit interface for image and video uploads.",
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
                <div class="project-card">
                    <h4 style="color:#ffffff; margin-top:0;">{p['title']}</h4>
                    <p style="color:#8b949e; font-size:13px;">{p['tech']}</p>
                    <p style="color:#c9d1d9;">{p['desc']}</p>
                    <a href="{p['link']}" target="_blank">View on GitHub</a>
                </div>
                """, unsafe_allow_html=True)

st.divider()

# --- CERTIFICATIONS ---
st.markdown('<p class="section-header">Certifications</p>', unsafe_allow_html=True)
certs = [
    "Data Analytics & Communication Training -- Anudip Foundation (Python, SQL, Analytics)",
    "4-week Foundations of AI Internship -- Microsoft, AICTE, Edunet Foundation",
    "Introduction to Large Language Models -- IIT-Madras (NPTEL/Swayam)",
    "AI Tools Workshop -- Be10x",
]
for c in certs:
    st.write(f"- {c}")

st.divider()

# --- EDUCATION ---
st.markdown('<p class="section-header">Education</p>', unsafe_allow_html=True)
st.write("""
**DPG Institute of Technology and Management** | Aug 2021 -- July 2025
B.Tech in Computer Science (Specialization in Data Science) | **Percentage: 88.5%**
Relevant Coursework: Data Analysis, Data Modeling, DBMS, Machine Learning, Deep Learning, NLP, Generative AI & LLMs
""")

st.divider()

# --- FOOTER ---
st.markdown("""
<div style="text-align:center; color:#8b949e; padding: 20px;">
    <p>garimagarg176@gmail.com | +91 8683812258</p>
    <p>
        <a href="https://linkedin.com/in/garima-garg-profile">LinkedIn</a> |
        <a href="https://github.com/Radhika0806">GitHub</a>
    </p>
</div>
""", unsafe_allow_html=True)
