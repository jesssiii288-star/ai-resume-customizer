import streamlit as st
from src.customizer import customize_resume, render_resume_markdown
from src.parser import extract_resume_text

st.set_page_config(page_title="AI Resume Customizer", layout="wide")
st.title("AI Resume Customizer")
st.caption("Upload or paste a standard resume and tailor it to a job description using Gemini.")

with st.sidebar:
    st.header("Settings")
    model = st.selectbox("Gemini Model", ["gemini-2.5-flash", "gemini-2.5-pro"], index=0)
    tone = st.selectbox(
        "Writing Style",
        ["Impact-focused & concise", "Technical & detailed", "Leadership & strategy"],
        index=0,
    )

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("1. Standard Resume")
    uploaded = st.file_uploader("Upload (.pdf, .docx, .txt, .md)", type=["pdf", "docx", "txt", "md"])
    pasted_resume = st.text_area("Or paste resume text", height=220)

    resume_text = ""
    if uploaded is not None:
        try:
            resume_text = extract_resume_text(uploaded.getvalue(), uploaded.name)
        except Exception as exc:
            st.error(str(exc))
    elif pasted_resume.strip():
        resume_text = pasted_resume.strip()

with col_right:
    st.subheader("2. Target Job Description")
    job_description = st.text_area("Paste the job description", height=315)

if st.button("Customize Resume", type="primary", width="stretch"):
    if not resume_text:
        st.warning("Please upload a resume file or paste resume text first.")
    elif not job_description.strip():
        st.warning("Please paste a job description first.")
    else:
        with st.spinner("Tailoring resume to job description..."):
            try:
                result = customize_resume(
                    resume_text=resume_text,
                    job_description=job_description.strip(),
                    model=model,
                    tone=tone,
                )
                md_output = render_resume_markdown(result)

                st.divider()
                st.subheader("Tailored Resume Preview")
                st.markdown(md_output)

                st.download_button(
                    label="Download Tailored Resume (.md)",
                    data=md_output.encode("utf-8"),
                    file_name="tailored_resume.md",
                    mime="text/markdown",
                )

                c1, c2 = st.columns(2)
                with c1:
                    st.markdown("**Matched JD Keywords**")
                    st.write(result.jd_keyword_matches)
                with c2:
                    st.markdown("**Resume Gaps / Notes**")
                    st.write(result.missing_or_gap_notes)
            except Exception as exc:
                st.error(f"Error: {exc}")
                