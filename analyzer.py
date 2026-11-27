
import re

SKILL_KEYWORDS = [
    "python",
    "java",
    "sql",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "generative ai",
    "data analysis",
    "data visualization",
    "power bi",
    "excel",
    "pandas",
    "numpy",
    "matplotlib",
    "tensorflow",
    "keras",
    "pytorch",
    "nlp",
    "computer vision",
    "opencv",
    "llm",
    "rag",
    "langchain",
    "langgraph",
    "streamlit",
    "flask",
    "fastapi",
    "api",
    "git",
    "github",
    "html",
    "css",
    "javascript",
    "communication",
    "leadership",
    "problem solving",
    "teamwork"
]


def normalize(text):
    return re.sub(r"\s+", " ", text.lower()).strip()


def extract_keywords(text):

    text = normalize(text)

    found = []

    for skill in SKILL_KEYWORDS:

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(skill)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text):
            found.append(skill)

    return found


def analyze_resume(resume_text, job_description):

    resume_keywords = extract_keywords(resume_text)

    job_keywords = extract_keywords(job_description)

    matched = [
        skill for skill in job_keywords
        if skill in resume_keywords
    ]

    missing = [
        skill for skill in job_keywords
        if skill not in resume_keywords
    ]

    if len(job_keywords) > 0:
        score = round(
            len(matched) / len(job_keywords) * 100
        )
    else:
        score = 0

    resume_lower = normalize(resume_text)

    sections = {
        "Education": "education" in resume_lower,
        "Skills": "skills" in resume_lower,
        "Projects": "projects" in resume_lower,
        "Experience": (
            "experience" in resume_lower
            or "internship" in resume_lower
        ),
        "Certifications": (
            "certifications" in resume_lower
            or "certificates" in resume_lower
        ),
        "Professional Summary": (
            "summary" in resume_lower
            or "objective" in resume_lower
        )
    }

    suggestions = []

    for section, found in sections.items():

        if not found:
            suggestions.append(
                f"Consider adding a {section} section."
            )

    if missing:
        suggestions.append(
            "Review missing job-description keywords "
            "and include relevant ones only if you genuinely "
            "have those skills."
        )

    if not suggestions:
        suggestions.append(
            "Your main resume sections are present. "
            "Improve your project descriptions and measurable results."
        )

    return {
        "score": score,
        "matched": matched,
        "missing": missing,
        "sections": sections,
        "suggestions": suggestions,
        "word_count": len(resume_text.split())
    }
