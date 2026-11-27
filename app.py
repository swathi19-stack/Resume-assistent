
import streamlit as st

from resume_parser import extract_resume_text
from analyzer import analyze_resume


st.set_page_config(
    page_title="AI Resume Assistant",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Assistant")

st.write("Upload your resume and get job-specific analysis.")

# User details
name = st.text_input("Enter your name")

# Resume upload
uploaded_file = st.file_uploader(
    "Upload your Resume",
    type=["pdf", "docx"]
)

# Job description
job_description = st.text_area(
    "Paste Job Description",
    height=200
)

# Analyze button
if st.button("Analyze My Resume", type="primary"):

    if not name.strip():
        st.warning("Please enter your name.")

    elif uploaded_file is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter the job description.")

    else:

        try:

            # Extract resume text
            resume_text = extract_resume_text(uploaded_file)

            if not resume_text.strip():
                st.error("No text found in the uploaded resume.")

            else:

                # Analyze resume
                result = analyze_resume(
                    resume_text,
                    job_description
                )

                st.success(f"Analysis completed for {name}!")

                st.divider()

                st.header("Resume Analysis Results")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Keyword Match",
                    f"{result['score']}%"
                )

                col2.metric(
                    "Matched Skills",
                    len(result["matched"])
                )

                col3.metric(
                    "Missing Skills",
                    len(result["missing"])
                )

                st.progress(result["score"] / 100)

                # Matched skills
                st.subheader("✅ Matched Skills")

                if result["matched"]:
                    st.write(", ".join(result["matched"]))
                else:
                    st.write("No matching skills found.")

                # Missing skills
                st.subheader("⚠️ Missing Skills")

                if result["missing"]:
                    st.write(", ".join(result["missing"]))
                else:
                    st.write("No missing keywords found.")

                # Resume sections
                st.subheader("📋 Resume Section Analysis")

                for section, found in result["sections"].items():

                    if found:
                        st.success(f"{section}: Available")
                    else:
                        st.warning(f"{section}: Missing or not detected")

                # Suggestions
                st.subheader("💡 Improvement Suggestions")

                for suggestion in result["suggestions"]:
                    st.write("•", suggestion)

                # Extracted text
                with st.expander("View extracted resume text"):
                    st.text(resume_text)

        except Exception as e:

            st.error(f"Something went wrong: {str(e)}")


st.divider()

st.caption("Developed using Python and Streamlit")
