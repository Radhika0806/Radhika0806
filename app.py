import streamlit as st

st.set_page_config(page_title="Garima Garg", page_icon="G", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&display=swap');

* {font-family: 'DM Sans', sans-serif;}

/* Light clean background */
.main {background-color: #fafafa !important;}
[data-testid="stAppViewContainer"] {background-color: #fafafa !important;}
[data-testid="stHeader"] {background-color: #fafafa !important;}

.hero-name {
    font-size: 44px; font-weight: 700; color: #1a1a1a;
    margin-bottom: 0; line-height: 1.2;
}
.hero-tagline {
    font-size: 16px; color: #777; font-weight: 400; margin-top: 6px;
}
.hero-links {margin-top: 16px;}
.hero-links a {
    color: #555 !important; text-decoration: none !important;
    padding: 7px 18px; border: 1px solid #ddd; border-radius: 20px;
    margin-right: 8px; font-size: 13px; transition: all 0.2s;
    display: inline-block; margin-bottom: 6px;
}
.hero-links a:hover {border-color: #333; color: #111 !important;}

.section-title {
    font-size: 13px; font-weight: 600; letter-spacing: 3px;
    text-transform: uppercase; color: #999; margin-top: 50px; margin-bottom: 16px;
}

.card {
    background: #fff; border: 1px solid #eee; border-radius: 12px;
    padding: 22px; margin: 6px 0; transition: all 0.2s;
}
.card:hover {border-color: #ccc; box-shadow: 0 2px 12px rgba(0,0,0,0.04);}

.stat-num {font-size: 28px; font-weight: 700; color: #1a1a1a;}
.stat-label {font-size: 11px; color: #999; text-transform: uppercase; letter-spacing: 1px;}

.tag {
    display: inline-block; padding: 5px 14px; margin: 3px;
    border-radius: 20px; font-size: 12px; font-weight: 500;
    background: #f0f0f0; color: #555; border: 1px solid #e5e5e5;
    transition: all 0.2s;
}
.tag:hover {background: #e8e8e8; color: #333;}

.timeline {
    border-left: 2px solid #e0e0e0; padding-left: 20px;
    margin-left: 8px; margin-bottom: 24px; position: relative;
}
.timeline::before {
    content: ''; position: absolute; left: -5px; top: 0;
    width: 8px; height: 8px; border-radius: 50%; background: #333;
}
.timeline-company {font-size: 14px; color: #333; font-weight: 600;}
.timeline-role {font-size: 15px; font-weight: 500; color: #1a1a1a;}
.timeline-date {font-size: 12px; color: #aaa;}
.timeline-text {color: #666; font-size: 13px; line-height: 1.7; margin-top: 8px;}

.project-card {
    background: #fff; border: 1px solid #eee; border-radius: 12px;
    padding: 22px; margin: 6px 0; min-height: 200px;
    transition: all 0.2s;
}
.project-card:hover {border-color: #ccc; box-shadow: 0 4px 16px rgba(0,0,0,0.05);}
.project-card h4 {color: #1a1a1a; margin: 0 0 6px 0; font-size: 15px; font-weight: 600;}
.project-card .tech {color: #aaa; font-size: 11px; letter-spacing: 0.5px; margin-bottom: 10px;}
.project-card .desc {color: #666; font-size: 13px; line-height: 1.6;}
.project-card a {
    color: #333 !important; text-decoration: none !important;
    font-size: 12px; font-weight: 600; display: inline-block; margin-top: 12px;
}
.project-card a:hover {color: #000 !important;}

.hobby-card {
    background: #fff; border: 1px solid #eee; border-radius: 12px;
    padding: 16px; text-align: center; transition: all 0.2s;
}
.hobby-card:hover {border-color: #ccc; box-shadow: 0 2px 10px rgba(0,0,0,0.04);}
.hobby-icon {font-size: 24px; margin-bottom: 6px;}
.hobby-title {font-size: 13px; font-weight: 600; color: #333;}
.hobby-sub {font-size: 11px; color: #aaa; margin-top: 2px;}

.cert-line {
    padding: 10px 0; border-bottom: 1px solid #f0f0f0;
    color: #555; font-size: 13px;
}

.footer {
    text-align: center; padding: 40px 20px; margin-top: 50px;
    border-top: 1px solid #eee;
}
.footer p {color: #aaa; font-size: 13px;}
.footer a {color: #555 !important; text-decoration: none !important; margin: 0 12px; font-weight: 500;}
.footer a:hover {color: #111 !important;}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

@media (max-width: 768px) {
    .hero-name {font-size: 30px !important;}
    .hero-tagline {font-size: 13px !important;}
    .hero-links a {padding: 5px 12px; font-size: 11px;}
    .stat-num {font-size: 22px;}
    .tag {padding: 4px 10px; font-size: 11px;}
    .project-card {min-height: auto; padding: 16px;}
    .hobby-card {padding: 12px;}
    [data-testid="column"] {
        width: 100% !important; flex: 100% !important; min-width: 100% !important;
    }
}
</style>
""", unsafe_allow_html=True)


# ======================== HERO ========================
st.markdown("")
st.markdown('<p class="hero-name">Garima Garg</p>', unsafe_allow_html=True)
st.markdown('<p class="hero-tagline">Data Analyst / BI Engineer / AI-ML Practitioner</p>', unsafe_allow_html=True)
st.markdown("""
<div class="hero-links">
    <a href="mailto:garimagarg176@gmail.com">Email</a>
    <a href="https://linkedin.com/in/garima-garg-profile" target="_blank">LinkedIn</a>
    <a href="https://github.com/Radhika0806" target="_blank">GitHub</a>
</div>
""", unsafe_allow_html=True)

st.markdown("")

# ======================== ABOUT ========================
st.markdown('<p class="section-title">About</p>', unsafe_allow_html=True)
st.markdown("""
<p style="color:#555; font-size:15px; line-height:1.9;">
I'm someone who finds rhythm in everything -- whether it's the pattern in a dataset,
the tempo of a piano piece, or the pace of a badminton rally.
I build dashboards that tell stories, write SQL that finds answers,
and design data models that make sense of chaos.
<br><br>
When I'm not at my desk, I'm probably on a court, stumbling through a Japanese sentence,
lost in a non-fiction book, or figuring out a new chord on the piano.
I love good conversations, team energy, and finding something interesting in everything.
</p>
""", unsafe_allow_html=True)

# ======================== STATS ========================
st.markdown("")
c1, c2, c3, c4 = st.columns(4)
stats = [("76.5%", "B.Tech Score"), ("6+", "Projects"), ("74K+", "Records Analyzed"), ("92%", "Model Accuracy")]
for col, (num, label) in zip([c1, c2, c3, c4], stats):
    with col:
        st.markdown(f'<div class="card" style="text-align:center;"><div class="stat-num">{num}</div><div class="stat-label">{label}</div></div>', unsafe_allow_html=True)

# ======================== SKILLS ========================
st.markdown('<p class="section-title">Skills</p>', unsafe_allow_html=True)
skills = ["Python", "SQL", "DAX", "Java", "Power BI", "Power Query", "Excel",
          "Streamlit", "Matplotlib", "Seaborn", "Data Modeling", "Data Warehousing",
          "ETL", "Data Quality", "API Integrations", "Data Pipelines",
          "Scikit-Learn", "PyTorch", "NLP", "RAG", "SHAP", "HuggingFace",
          "Deep Learning", "TensorFlow", "GitHub", "Jupyter", "Flask", "REST APIs"]
tags = " ".join([f'<span class="tag">{s}</span>' for s in skills])
st.markdown(tags, unsafe_allow_html=True)

# ======================== EDUCATION ========================
st.markdown('<p class="section-title">Education</p>', unsafe_allow_html=True)
st.markdown("""
<div class="card">
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap;">
        <div>
            <div style="font-size:16px; font-weight:600; color:#1a1a1a;">DPG Institute of Technology and Management</div>
            <div style="font-size:13px; color:#777; margin-top:4px;">B.Tech in Computer Science (Data Science) &bull; Rank #4 in Department</div>
        </div>
        <div style="text-align:right;">
            <div style="font-size:22px; font-weight:700; color:#1a1a1a;">76.5%</div>
            <div style="font-size:11px; color:#aaa;">2021 -- 2025</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ======================== EXPERIENCE ========================
st.markdown('<p class="section-title">Experience</p>', unsafe_allow_html=True)

st.markdown("""
<div class="timeline">
    <div class="timeline-company">AnythingAI</div>
    <div class="timeline-role">AI / Data Analytics Intern</div>
    <div class="timeline-date">Mar 2026 -- Present</div>
    <div class="timeline-text">
        Building automated reporting dashboards, analyzing large-scale datasets,
        performing data quality checks, and optimizing data pipelines with Python.
    </div>
</div>
<div class="timeline">
    <div class="timeline-company">Doneship Technologies</div>
    <div class="timeline-role">Technology & Management Intern</div>
    <div class="timeline-date">June 2023 -- Sep 2023</div>
    <div class="timeline-text">
        Led a 5-member team for data collection and analysis. Built a predictive model
        deployed as a Flask dashboard. Delivered insights to stakeholders.
    </div>
</div>
""", unsafe_allow_html=True)

# ======================== PROJECTS ========================
st.markdown('<p class="section-title">Projects</p>', unsafe_allow_html=True)

projects = [
    ("HR Analytics BI Dashboard", "Power BI / DAX / Power Query / Data Modeling",
     "Interactive dashboard analyzing employee attrition, demographics, salary trends, and satisfaction KPIs with DAX measures.",
     "https://github.com/Radhika0806/HR-Analytics-PowerBI-Dashboard"),
    ("Customer Churn Prediction", "Python / SQL / Scikit-learn / SHAP / Streamlit",
     "Analyzed 10K+ bank records. Classification model (ROC-AUC 0.85) with SHAP explainability deployed as Streamlit dashboard.",
     "https://github.com/Radhika0806/Customer-Churn-Prediction"),
    ("Sentiment Analysis & Reporting", "Python / NLP / TF-IDF / NLTK / Streamlit",
     "92% accuracy classifier on 74K+ tweets. Aspect-based analysis and automated batch reporting with CSV export.",
     "https://github.com/Radhika0806/Sentiment-Analysis"),
    ("Legal Doc Summarizer + RAG", "Python / BART / RAG / ChromaDB / Streamlit",
     "Fine-tuned BART for legal summarization. RAG pipeline indexing 100+ documents into ChromaDB for semantic Q&A.",
     "https://github.com/Radhika0806/Legal-Document-Summarization"),
    ("Car Price NLP Chatbot", "Python / Scikit-learn / Flask / Streamlit",
     "Random Forest model (R-squared 0.95+) with NLP chatbot for natural language price queries.",
     "https://github.com/Radhika0806/DANLC-ANP-C8631-Garima"),
    ("License Plate Detection", "Python / YOLOv8 / OpenCV / Streamlit",
     "YOLOv8 model (mAP 94%+) with real-time inference for license plate recognition.",
     "https://github.com/Radhika0806/Object-Detection-using-YOLO"),
]

for i in range(0, len(projects), 2):
    cols = st.columns(2)
    for j, col in enumerate(cols):
        if i + j < len(projects):
            title, tech, desc, link = projects[i + j]
            with col:
                st.markdown(f"""
                <div class="project-card">
                    <h4>{title}</h4>
                    <div class="tech">{tech}</div>
                    <div class="desc">{desc}</div>
                    <a href="{link}" target="_blank">View on GitHub &rarr;</a>
                </div>
                """, unsafe_allow_html=True)

# ======================== CERTIFICATIONS ========================
st.markdown('<p class="section-title">Certifications</p>', unsafe_allow_html=True)
certs = [
    "Data Analytics & Communication -- Anudip Foundation",
    "Foundations of AI Internship -- Microsoft, AICTE, Edunet Foundation",
    "Intro to Large Language Models -- IIT-Madras (NPTEL)",
    "AI Tools Workshop -- Be10x",
]
for c in certs:
    st.markdown(f'<div class="cert-line">{c}</div>', unsafe_allow_html=True)

# ======================== BEYOND WORK ========================
st.markdown('<p class="section-title">Beyond the code</p>', unsafe_allow_html=True)

st.markdown("""
<p style="color:#777; font-size:13px; margin-bottom:16px;">
The best version of me isn't behind a screen.
</p>
""", unsafe_allow_html=True)

c1, c2, c3, c4, c5 = st.columns(5)
hobbies = [
    ("🏸", "Badminton", "Competitive"),
    ("🏀", "Sports", "Basketball, Volleyball, Kho-Kho"),
    ("🎹", "Piano", "Learning"),
    ("🇯🇵", "Japanese", "Currently studying"),
    ("📚", "Non-Fiction", "Always reading"),
]
for col, (icon, title, sub) in zip([c1, c2, c3, c4, c5], hobbies):
    with col:
        st.markdown(f"""
        <div class="hobby-card">
            <div class="hobby-icon">{icon}</div>
            <div class="hobby-title">{title}</div>
            <div class="hobby-sub">{sub}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("")
st.markdown("""
<p style="color:#555; font-size:14px; line-height:1.8;">
Data gives me structure. Sports give me energy. Music gives me patience.
Books give me perspective. And people make all of it worth doing.
<br><span style="color:#aaa; font-style:italic;">まだまだ学んでいます -- still learning, always.</span>
</p>
""", unsafe_allow_html=True)

# ======================== FOOTER ========================
st.markdown("""
<div class="footer">
    <p>Let's talk data, books, or badminton.</p>
    <p>
        <a href="mailto:garimagarg176@gmail.com">Email</a>
        <a href="https://linkedin.com/in/garima-garg-profile" target="_blank">LinkedIn</a>
        <a href="https://github.com/Radhika0806" target="_blank">GitHub</a>
    </p>
    <p style="margin-top:16px; font-size:10px; color:#ccc;">Made with curiosity</p>
</div>
""", unsafe_allow_html=True)
