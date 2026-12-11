import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from src.schemas import TailoredResume

load_dotenv()


def get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set. Add it to your .env file.")
    return genai.Client(api_key=api_key)


def customize_resume(
    resume_text: str,
    job_description: str,
    model: str = "gemini-2.5-flash",
    tone: str = "Impact-focused & concise",
) -> TailoredResume:
    client = get_client()

    system_instruction = (
        "You are an expert resume strategist. Tailor the candidate's resume to the target "
        "job description. Rules:\n"
        "1. Never invent employers, job titles, degrees, dates, tools, or metrics not present in the resume.\n"
        "2. Reframe and reorder existing experience and skills to highlight relevant overlap.\n"
        "3. List genuine gaps in missing_or_gap_notes so the candidate knows what to address in interviews."
    )

    prompt = (
        f"Tone style: {tone}\n\n"
        f"=== CANDIDATE RESUME ===\n{resume_text}\n\n"
        f"=== TARGET JOB DESCRIPTION ===\n{job_description}"
    )

    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            response_mime_type="application/json",
            response_schema=TailoredResume,
            temperature=0.3,
        ),
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return TailoredResume.model_validate_json(response.text)


def render_resume_markdown(data: TailoredResume) -> str:
    lines = [
        f"# {data.candidate_name}",
        f"**{data.headline}**",
        "",
        "## Summary",
        data.summary,
        "",
        "## Key Skills",
        ", ".join(data.skills_prioritized),
        "",
        "## Experience",
    ]

    for role in data.experience:
        lines.append(f"### {role.title} — {role.company} ({role.period})")
        for bullet in role.bullets:
            lines.append(f"- {bullet}")
        lines.append("")

    return "\n".join(lines).strip()
