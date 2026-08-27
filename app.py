import streamlit as st
from pathlib import Path
import tempfile
from screening_agent import run_screening

st.set_page_config(page_title="AI Resume Screening Agent", layout="wide")
st.title("AI Resume Screening Agent")
st.caption("Explainable NLP-based candidate ranking")

jd_file = st.file_uploader("Upload Job Description", type=["txt"])
resume_files = st.file_uploader("Upload 10+ resumes", type=["pdf","docx","txt"], accept_multiple_files=True)

if st.button("Screen Candidates", type="primary"):
    if not jd_file or not resume_files:
        st.error("Please upload a job description and at least one resume.")
        st.stop()

    with tempfile.TemporaryDirectory() as tmp:
        jd_path = Path(tmp) / "job_description.txt"
        jd_path.write_bytes(jd_file.getvalue())
        resume_dir = Path(tmp) / "resumes"
        resume_dir.mkdir()
        for f in resume_files:
            (resume_dir / f.name).write_bytes(f.getvalue())

        with st.spinner("Parsing and ranking candidates..."):
            df = run_screening(str(jd_path), str(resume_dir))

    st.success(f"Screened {len(df)} candidates.")
    st.dataframe(df, use_container_width=True)
    st.download_button("Download CSV", df.to_csv(index=False), "ranked_candidates.csv", "text/csv")
