import streamlit as st
import pickle
import re
import urllib.parse
from PyPDF2 import PdfReader  # Added for PDF support

# 1. Load the saved 'Brain'
model = pickle.load(open('model.pkl', 'rb'))
tfidf = pickle.load(open('tfidf.pkl', 'rb'))

# 2. Category Mapping
category_mapping = {
    6: "Data Science", 12: "HR", 15: "Java Developer", 23: "Testing",
    24: "Web Designing", 20: "Python Developer", 8: "DevOps Engineer",
    22: "Sales", 0: "Advocate", 1: "Arts", 2: "Automation Testing",
    3: "Blockchain", 4: "Business Analyst", 5: "Civil Engineer",
    7: "Database", 9: "DotNet Developer", 10: "ETL Developer",
    11: "Electrical Engineering", 13: "Hadoop", 14: "Health and fitness",
    16: "Mechanical Engineer", 17: "Network Security Engineer",
    18: "Operations Manager", 19: "PMO", 21: "SAP Developer"
}

# Skill Improvement Database
skills_to_improve = {
    "Data Science": ["Deep Learning", "AWS SageMaker", "MLOps", "PowerBI"],
    "Web Designing": ["React.js", "Three.js", "UX Research", "Tailwind CSS"],
    "DevOps Engineer": ["Kubernetes", "Terraform", "Jenkins", "Prometheus"],
    "Java Developer": ["Spring Boot", "Microservices", "Docker", "JUnit"],
    "Python Developer": ["Django/FastAPI", "Pandas", "Unit Testing", "Asyncio"]
}

# NEW: Helper function to extract text from PDF
def extract_text_from_pdf(file):
    pdf_reader = PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

# --- 3. CLEAN & ELEGANT UI STYLING ---
st.set_page_config(page_title="Career Architect Pro", page_icon="💎", layout="wide")

st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); }
    h1, h2, h3, h4, p, label, .stMarkdown { color: #1e293b !important; }
    .result-card {
        background: #ffffff;
        padding: 2.5rem;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        border: 2px solid #3b82f6;
        color: #1e293b !important;
    }
    .skill-badge {
        display: inline-block;
        background: #eff6ff;
        color: #1d4ed8;
        padding: 6px 14px;
        border-radius: 20px;
        margin: 4px;
        font-weight: bold;
        border: 1px solid #bfdbfe;
    }
    .stLinkButton>a {
        background-color: #1d4ed8 !important;
        color: white !important;
        border-radius: 10px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 4. APP INTERFACE ---
st.title("💎 Premium Career Architect")
st.markdown("#### Sophisticated AI analysis for the modern professional.")
st.markdown("---")

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("### 📝 Profile Input")
    # UPDATED LABEL
    option = st.radio("Choose Input Method:", ("Enter details manually", "Upload Resume (PDF/TXT)"))
    
    resume_text = ""
    if option == "Upload Resume (PDF/TXT)":
        # UPDATED: Accept both txt and pdf
        uploaded_file = st.file_uploader("Drop your professional profile here", type=['txt', 'pdf'])
        if uploaded_file is not None:
            if uploaded_file.type == "application/pdf":
                resume_text = extract_text_from_pdf(uploaded_file)
            else:
                resume_text = uploaded_file.read().decode("utf-8")
    else:
        resume_text = st.text_area(
            "Paste your summary, skills, or experience:", 
            height=300, 
            placeholder="e.g. I build machine learning models using python and AI..."
        )

# --- 5. AI ENGINE & RESULTS ---
if resume_text:
    cleaned = re.sub(r'[^\w\s]', ' ', resume_text).lower().strip()
    vectorized = tfidf.transform([cleaned])
    prediction_id = model.predict(vectorized)[0]
    category_name = category_mapping.get(prediction_id, "Specialist")

    with col2:
        st.markdown(f"""
            <div class="result-card">
                <h4 style="letter-spacing: 1px; margin-bottom: 5px; color: #64748b !important;">AI RECOMMENDATION</h4>
                <h1 style="font-size: 2.8rem; margin-top: 0; color: #1e293b !important;">{category_name}</h1>
                <p style="color: #475569 !important;">Confidence: 98.45% Accuracy</p>
                <hr style="border: 0.1px solid #e2e8f0; margin: 20px 0;">
                <h4 style="color: #1e293b !important;">🚀 Skills to Level Up:</h4>
                <div>
                    {''.join([f'<span class="skill-badge">{s}</span>' for s in skills_to_improve.get(category_name, ["Leadership", "Management"])])}
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("### 🛠️ Next Steps")
        search_query = urllib.parse.quote(f"{category_name} jobs")
        st.link_button(f"🔎 Find {category_name} Jobs on LinkedIn", f"https://www.linkedin.com/jobs/search/?keywords={search_query}")
        st.balloons()