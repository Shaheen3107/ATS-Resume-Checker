# 📄 ATS Resume Checker

An AI-powered Resume ATS (Applicant Tracking System) checker that analyzes 
how well your resume matches a job description using both keyword matching 
and semantic understanding.

## 🚀 Live Demo
[Click here to try it](YOUR_STREAMLIT_LINK_HERE)

## 📸 Screenshot
![ATS Resume Checker](screenshot.png)

## 🔍 How It Works
1. Upload your resume as PDF
2. Paste the job description
3. Get instant ATS score with missing keywords

## 📊 Scoring System
| Score | Match Level |
|-------|-------------|
| 70%+ | Strong Match ✅ |
| 50-70% | Moderate Match ⚠️ |
| Below 50% | Weak Match ❌ |

## 🧠 Two Scoring Methods
- **TF-IDF Score** — Exact keyword matching between resume and JD
- **Semantic Score** — BERT-based meaning matching using Hugging Face
- **Final Score** — Average of both for accurate result

## 🛠️ Tech Stack
- Python
- Streamlit
- Hugging Face Sentence Transformers (all-MiniLM-L6-v2)
- Scikit-learn (TF-IDF + Cosine Similarity)
- PyPDF2
- NLTK

## ⚙️ Features
- PDF resume upload and text extraction
- Text preprocessing — lowercase, regex, tokenization, stopword removal, lemmatization
- TF-IDF vectorization and cosine similarity scoring
- BERT semantic similarity scoring
- Missing keywords detection
- Match level indicator with progress bar

## 🏃 Run Locally

**Clone the repo:**
```bash
git clone https://github.com/YOUR_USERNAME/ats-resume-checker.git
cd ats-resume-checker
```

**Create virtual environment:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Install dependencies:**
```bash
pip install -r requirements.txt
```

**Run the app:**
```bash
python -m streamlit run app.py
```

## 📦 Requirements
streamlit
transformers
sentence-transformers
scikit-learn
PyPDF2
pandas
numpy
nltk
torch

## 👤 Author
Shaheen Akram
- GitHub: [@Shaheen3107](https://github.com/Shaheen3107)
- LinkedIn: YOUR_LINKEDIN_HERE

## 📝 Project Highlights
- Built end-to-end NLP pipeline from scratch
- Combined traditional ML (TF-IDF) with modern DL (BERT) for better accuracy
- Semantic score of 91%+ on matched resumes
- Deployed on Streamlit Cloud