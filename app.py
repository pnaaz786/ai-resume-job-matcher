import streamlit as st

from resume_parser import extract_text_from_pdf
from matcher import analyze_resume


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="AI Resume Matcher",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

    /* Main background */
    .stApp {
        background: #0b1120;
    }

    /* Main container */
    .block-container {
        max-width: 1200px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Header */
    .hero {
        padding: 35px;
        border-radius: 20px;
        background: linear-gradient(
            135deg,
            #111827 0%,
            #172554 50%,
            #1e1b4b 100%
        );
        border: 1px solid #26334d;
        margin-bottom: 30px;
    }

    .hero-title {
        font-size: 42px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .hero-subtitle {
        color: #a5b4fc;
        font-size: 17px;
    }

    /* Cards */
    .card {
        background: #111827;
        padding: 25px;
        border-radius: 18px;
        border: 1px solid #26334d;
        min-height: 180px;
    }

    .card-title {
        font-size: 21px;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .card-text {
        color: #94a3b8;
        font-size: 14px;
    }

    /* Score cards */
    .score-card {
        background: #111827;
        border: 1px solid #26334d;
        border-radius: 18px;
        padding: 22px;
        text-align: center;
    }

    .score-label {
        color: #94a3b8;
        font-size: 14px;
    }

    .score-value {
        font-size: 36px;
        font-weight: 800;
        margin-top: 8px;
    }

    /* Skill badges */
    .skill {
        display: inline-block;
        padding: 7px 13px;
        margin: 5px;
        border-radius: 20px;
        background: #172554;
        color: #bfdbfe;
        border: 1px solid #1d4ed8;
        font-size: 13px;
    }

    /* Section title */
    .section-title {
        font-size: 25px;
        font-weight: 750;
        margin-top: 25px;
        margin-bottom: 15px;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #64748b;
        margin-top: 50px;
        padding: 20px;
        border-top: 1px solid #1e293b;
    }

</style>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🤖 AI Resume Matcher")

    st.markdown("---")

    st.markdown("### How it works")

    st.markdown("""
    **1.** Upload your resume  
      
    **2.** Paste the job description  
      
    **3.** Click Analyze Resume  
      
    **4.** Get your match score  
      
    **5.** Identify missing skills
    """)

    st.markdown("---")

    st.markdown("### 🚀 Features")

    st.markdown("""
    - 📄 PDF Resume Parsing
    - 🧠 NLP Similarity
    - 🎯 Skill Matching
    - 📊 Match Score
    - ⚠️ Skill Gap Analysis
    - 💡 Career Recommendations
    """)

    st.markdown("---")

    st.caption("AI Resume & Job Match Assistant")
    st.caption("Built with Python + Streamlit")


# =========================================================
# HERO HEADER
# =========================================================

st.markdown("""
<div class="hero">

    <div class="hero-title">
        🤖 AI Resume & Job Match Assistant
    </div>

    <div class="hero-subtitle">
        Analyze your resume against a job description using
        NLP-based matching and skill gap analysis.
    </div>

</div>
""", unsafe_allow_html=True)


# =========================================================
# INPUT SECTION
# =========================================================

st.markdown(
    '<div class="section-title">📋 Resume Analysis</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2, gap="large")


# ---------------------------------------------------------
# Resume Upload
# ---------------------------------------------------------

with left:

    st.markdown("""
    <div class="card">

        <div class="card-title">
            📄 Upload Your Resume
        </div>

        <div class="card-text">
            Upload your resume in PDF format.
            Our system will extract the text automatically.
        </div>

    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose Resume PDF",
        type=["pdf"],
        label_visibility="collapsed"
    )

    if uploaded_file:

        st.success(
            f"✅ {uploaded_file.name} uploaded successfully"
        )


# ---------------------------------------------------------
# Job Description
# ---------------------------------------------------------

with right:

    st.markdown("""
    <div class="card">

        <div class="card-title">
            💼 Job Description
        </div>

        <div class="card-text">
            Paste the job description you want to
            compare your resume against.
        </div>

    </div>
    """, unsafe_allow_html=True)

    job_description = st.text_area(
        "Job Description",
        height=170,
        placeholder=(
            "Example:\n\n"
            "We are looking for a Data Scientist "
            "with Python, Machine Learning, NLP, "
            "SQL and Deep Learning skills..."
        ),
        label_visibility="collapsed"
    )


# =========================================================
# ANALYZE BUTTON
# =========================================================

st.markdown("")

analyze = st.button(
    "🚀  Analyze My Resume",
    type="primary",
    use_container_width=True
)


# =========================================================
# ANALYSIS
# =========================================================

if analyze:

    if uploaded_file is None:

        st.warning(
            "⚠️ Please upload your resume PDF first."
        )

        st.stop()


    if not job_description.strip():

        st.warning(
            "⚠️ Please paste the job description first."
        )

        st.stop()


    # -----------------------------------------------------
    # Processing
    # -----------------------------------------------------

    with st.spinner(
        "🧠 AI is analyzing your resume..."
    ):

        resume_text = extract_text_from_pdf(
            uploaded_file
        )

        if not resume_text:

            st.error(
                "❌ Could not extract text from this PDF."
            )

            st.stop()


        results = analyze_resume(
            resume_text,
            job_description
        )


    # =====================================================
    # RESULTS HEADER
    # =====================================================

    st.markdown(
        '<div class="section-title">📊 Resume Match Results</div>',
        unsafe_allow_html=True
    )


    score = results["final_score"]
    similarity = results["similarity_score"]
    skill_score = results["skill_score"]


    # =====================================================
    # SCORE CARDS
    # =====================================================

    c1, c2, c3 = st.columns(3, gap="medium")


    with c1:

        st.markdown(f"""
        <div class="score-card">

            <div class="score-label">
                🎯 Overall Match
            </div>

            <div class="score-value">
                {score}%
            </div>

        </div>
        """, unsafe_allow_html=True)


    with c2:

        st.markdown(f"""
        <div class="score-card">

            <div class="score-label">
                🧠 NLP Similarity
            </div>

            <div class="score-value">
                {similarity}%
            </div>

        </div>
        """, unsafe_allow_html=True)


    with c3:

        st.markdown(f"""
        <div class="score-card">

            <div class="score-label">
                🛠️ Skill Match
            </div>

            <div class="score-value">
                {skill_score}%
            </div>

        </div>
        """, unsafe_allow_html=True)


    st.markdown("")

    st.progress(
        min(score / 100, 1.0)
    )


    # =====================================================
    # SKILL ANALYSIS
    # =====================================================

    matched = results["matched_skills"]
    missing = results["missing_skills"]


    st.markdown(
        '<div class="section-title">🛠️ Skill Analysis</div>',
        unsafe_allow_html=True
    )


    col1, col2 = st.columns(2, gap="large")


    # -----------------------------------------------------
    # MATCHED SKILLS
    # -----------------------------------------------------

    with col1:

        st.markdown("### ✅ Skills You Match")

        if matched:

            skills_html = ""

            for skill in matched:

                skills_html += (
                    f'<span class="skill">'
                    f'✓ {skill.title()}'
                    f'</span>'
                )

            st.markdown(
                skills_html,
                unsafe_allow_html=True
            )

        else:

            st.info(
                "No matching skills detected."
            )


    # -----------------------------------------------------
    # MISSING SKILLS
    # -----------------------------------------------------

    with col2:

        st.markdown("### ⚠️ Skills to Improve")

        if missing:

            for skill in missing:

                st.warning(
                    skill.title()
                )

        else:

            st.success(
                "🎉 No major skill gaps detected!"
            )


    # =====================================================
    # DETECTED SKILLS
    # =====================================================

    st.markdown(
        '<div class="section-title">🔍 Detected Skills</div>',
        unsafe_allow_html=True
    )


    tab1, tab2 = st.tabs(
        [
            "📄 Resume Skills",
            "💼 Job Skills"
        ]
    )


    # Resume skills
    with tab1:

        resume_skills = results[
            "resume_skills"
        ]

        if resume_skills:

            st.write(
                ", ".join(
                    skill.title()
                    for skill in resume_skills
                )
            )

        else:

            st.info(
                "No predefined technical skills detected."
            )


    # Job skills
    with tab2:

        job_skills = results[
            "job_skills"
        ]

        if job_skills:

            st.write(
                ", ".join(
                    skill.title()
                    for skill in job_skills
                )
            )

        else:

            st.info(
                "No predefined technical skills detected."
            )


    # =====================================================
    # RECOMMENDATION
    # =====================================================

    st.markdown(
        '<div class="section-title">💡 AI Recommendation</div>',
        unsafe_allow_html=True
    )


    if score >= 80:

        st.success(
            "🎯 Strong alignment! Your resume matches "
            "this job well. Highlight your relevant "
            "projects, achievements and experience."
        )

    elif score >= 60:

        st.info(
            "📈 Good potential match. Strengthen the "
            "missing skills and add relevant projects "
            "to improve your resume."
        )

    else:

        st.warning(
            "🔧 Your resume has some noticeable gaps "
            "for this role. Consider improving the "
            "missing technical skills and tailoring "
            "your resume."
        )


    # =====================================================
    # ACTION PLAN
    # =====================================================

    if missing:

        st.markdown(
            '<div class="section-title">🚀 Suggested Action Plan</div>',
            unsafe_allow_html=True
        )

        for skill in missing[:5]:

            st.write(
                f"➡️ Learn / strengthen **{skill.title()}**"
            )


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">

    🤖 <b>AI Resume & Job Match Assistant</b><br>

    Built with Python • Streamlit • NLP • Machine Learning

</div>
""", unsafe_allow_html=True)