import re
import PyPDF2
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('punkt_tab', quiet=True)

# Load semantic model
model = SentenceTransformer('all-MiniLM-L6-v2')

# ── 1. PDF Extraction ──
def extract_text_from_pdf(uploaded_file):
    try:
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

# ── 2. Text Cleaning ──
def clean_text(text):
    text = text.lower()
    text = re.sub(r'/', ' ', text)       # slash → space
    text = re.sub(r'-', ' ', text)       # hyphen → space
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    important_words = {'knowledge', 'experience', 'understanding', 'ability'}
    stop_words = stop_words - important_words
    tokens = [w for w in tokens if w not in stop_words]
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(w) for w in tokens]
    return ' '.join(tokens)

# ── 3. TF-IDF Score ──
def get_ats_score(resume_text, job_description):
    cleaned_resume = clean_text(resume_text)
    cleaned_jd = clean_text(job_description)
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([cleaned_resume, cleaned_jd])
    score = cosine_similarity(vectors[0], vectors[1])[0][0]
    return round(score * 100, 2)

# ── 4. Semantic Score ──
def get_semantic_score(resume_text, job_description):
    cleaned_resume = clean_text(resume_text)
    cleaned_jd = clean_text(job_description)
    resume_embedding = model.encode([cleaned_resume])
    jd_embedding = model.encode([cleaned_jd])
    score = cosine_similarity(resume_embedding, jd_embedding)[0][0]
    return round(float(score) * 100, 2)

# ── 5. Missing Keywords ──
def get_missing_keywords(resume_text, job_description):
    cleaned_resume = clean_text(resume_text)
    cleaned_jd = clean_text(job_description)
    resume_words = set(cleaned_resume.split())
    jd_words = set(cleaned_jd.split())
    missing = jd_words - resume_words
    missing = [w for w in missing if len(w) > 3]
    return sorted(missing)

# ── 6. Score Label ──
def get_score_label(score):
    if score >= 70:
        return "Strong Match", "green"
    elif score >= 50:
        return "Moderate Match", "orange"
    else:
        return "Weak Match", "red"