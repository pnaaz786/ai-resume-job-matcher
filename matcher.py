import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Common technical skills
SKILLS = [
    "python",
    "java",
    "sql",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "ai",
    "data science",
    "data analysis",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "keras",
    "nlp",
    "natural language processing",
    "computer vision",
    "opencv",
    "statistics",
    "excel",
    "power bi",
    "tableau",
    "aws",
    "azure",
    "google cloud",
    "docker",
    "git",
    "github",
    "flask",
    "django",
    "fastapi",
    "streamlit",
    "mongodb",
    "mysql",
    "postgresql",
    "html",
    "css",
    "javascript",
    "react",
]


def clean_text(text):
    """
    Basic text cleaning for NLP processing.
    """

    text = text.lower()

    text = re.sub(
        r"[^a-zA-Z0-9\s+#.-]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


def extract_skills(text):
    """
    Detect predefined technical skills
    from resume/job description.
    """

    text = clean_text(text)

    found_skills = []

    for skill in SKILLS:

        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        if re.search(pattern, text):

            found_skills.append(skill)

    return sorted(
        list(set(found_skills))
    )


def calculate_similarity(resume_text, job_description):
    """
    Calculate semantic similarity using TF-IDF
    and cosine similarity.
    """

    resume_text = clean_text(resume_text)
    job_description = clean_text(job_description)

    if not resume_text or not job_description:
        return 0.0

    documents = [
        resume_text,
        job_description
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    tfidf_matrix = vectorizer.fit_transform(
        documents
    )

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(
        similarity * 100,
        2
    )


def calculate_skill_match(
    resume_skills,
    job_skills
):
    """
    Calculate percentage of job skills
    present in the resume.
    """

    if not job_skills:

        return 0.0

    matched_skills = set(
        resume_skills
    ).intersection(
        set(job_skills)
    )

    score = (
        len(matched_skills)
        / len(job_skills)
    ) * 100

    return round(
        score,
        2
    )


def analyze_resume(
    resume_text,
    job_description
):
    """
    Main resume analysis function.

    Returns:
    - final score
    - NLP similarity
    - skill match
    - matched skills
    - missing skills
    - detected resume skills
    - detected job skills
    """

    # Detect skills
    resume_skills = extract_skills(
        resume_text
    )

    job_skills = extract_skills(
        job_description
    )

    # Find matching skills
    matched_skills = sorted(
        list(
            set(resume_skills)
            & set(job_skills)
        )
    )

    # Find missing skills
    missing_skills = sorted(
        list(
            set(job_skills)
            - set(resume_skills)
        )
    )

    # NLP similarity
    similarity_score = calculate_similarity(
        resume_text,
        job_description
    )

    # Skill match
    skill_score = calculate_skill_match(
        resume_skills,
        job_skills
    )

    # Final weighted score
    final_score = (
        similarity_score * 0.6
        + skill_score * 0.4
    )

    final_score = round(
        final_score,
        2
    )

    return {

        "final_score": final_score,

        "similarity_score": similarity_score,

        "skill_score": skill_score,

        "matched_skills": matched_skills,

        "missing_skills": missing_skills,

        "resume_skills": resume_skills,

        "job_skills": job_skills
    }