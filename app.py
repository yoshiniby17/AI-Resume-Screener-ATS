import streamlit as st
from PyPDF2 import PdfReader
from modules.matcher import calculate_match
from modules.resume_parser import extract_skills

st.title("AI-Powered Resume Screening & ATS System")
uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)
resume_text = ""

if uploaded_file is not None:

    pdf = PdfReader(uploaded_file)

    for page in pdf.pages:
        resume_text += page.extract_text()

jd_text = st.text_area("Paste Job Description")

if st.button("Analyze"):

    score = calculate_match(resume_text, jd_text)
    
    st.metric("ATS Score", f"{score}%")
    st.success(f"Resume Match Score: {score}%")

    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(jd_text))

    st.write("### Skills Found")
    st.write(list(resume_skills))

    missing = jd_skills - resume_skills

    st.write("### Missing Skills")
    st.write(list(missing))

    if score >= 75:
        st.success("Highly Recommended")

    elif score >= 50:
        st.warning("Moderately Recommended")

    else:
        st.error("Not Recommended")