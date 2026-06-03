import streamlit as st
from utils import (extract_text_from_pdf, get_ats_score, 
                   get_semantic_score, get_missing_keywords, 
                   get_score_label)

# ── Page Config ──
st.set_page_config(
    page_title="ATS Resume Checker",
    page_icon="📄",
    layout="centered"
)

# ── Header ──
st.title("📄 ATS Resume Checker")
st.markdown("Check how well your resume matches a job description")
st.divider()

# ── Input Section ──
col1, col2 = st.columns(2)

with col1:
    st.subheader("📎 Upload Resume")
    uploaded_file = st.file_uploader("Upload PDF only", type=['pdf'])

with col2:
    st.subheader("📝 Job Description")
    job_description = st.text_area("Paste job description here", height=200)

st.divider()

# ── Check Button ──
if st.button("🔍 Check ATS Score", use_container_width=True):

    # Validation
    if uploaded_file is None:
        st.warning("⚠️ Please upload your resume PDF")
    elif job_description.strip() == "":
        st.warning("⚠️ Please paste a job description")
    else:
        with st.spinner("Analyzing your resume..."):

            # Extract text
            resume_text = extract_text_from_pdf(uploaded_file)

            # Get scores
            tfidf_score = get_ats_score(resume_text, job_description)
            semantic_score = get_semantic_score(resume_text, job_description)
            final_score = round((tfidf_score + semantic_score) / 2, 2)

            # Get label
            label, color = get_score_label(final_score)

            # Get missing keywords
            missing = get_missing_keywords(resume_text, job_description)

        # ── Results ──
        st.subheader("📊 Results")
        st.divider()

        # Three score columns
        c1, c2, c3 = st.columns(3)
        with c1:
            st.metric("TF-IDF Score", f"{tfidf_score}%")
        with c2:
            st.metric("Semantic Score", f"{semantic_score}%")
        with c3:
            st.metric("Final Score", f"{final_score}%")

        st.divider()

        # Match label
        st.markdown(f"### Match Level: :{color}[{label}]")

        # Progress bar
        st.progress(int(final_score))

        st.divider()

        # Missing keywords
        st.subheader("❌ Missing Keywords")
        if missing:
            # Show as tags
            keywords_text = "  |  ".join(missing[:20])
            st.warning(keywords_text)
        else:
            st.success("✅ No major keywords missing!")

        st.divider()

        # Resume text preview
        with st.expander("📄 View Extracted Resume Text"):
            st.text(resume_text[:1000])