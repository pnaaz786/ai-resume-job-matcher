# AI Resume and Job Match Assistant

Upload a resume (PDF), paste a job description, and see how well they match.

## What it does
- Extracts text from the PDF with PyPDF2
- Compares resume and job description using TF-IDF and cosine similarity
- Matches skills from a predefined list and shows the missing ones
- Overall score = 60% text similarity + 40% skill match

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Limitations
Keyword based: it does not understand synonyms, and only finds skills in its list. Scanned PDFs are not supported. The score is a guide, not a hiring decision.
