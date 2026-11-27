
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


def generate_resume_suggestions(
    resume_text,
    job_description
):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "Please configure your Gemini API key in the .env file."

    try:

        client = genai.Client(api_key=api_key)

        prompt = f"""
        You are an expert AI resume assistant.

        Analyze the candidate's resume against
        the given job description.

        Provide:

        1. Professional summary.
        2. Resume improvement suggestions.
        3. Better project descriptions.
        4. Missing skills.
        5. Important keywords.
        6. Interview preparation suggestions.

        IMPORTANT:
        Never invent skills, qualifications,
        experience, or achievements.

        RESUME:
        {resume_text[:12000]}

        JOB DESCRIPTION:
        {job_description[:8000]}
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:

        return f"Gemini API Error: {str(e)}"
