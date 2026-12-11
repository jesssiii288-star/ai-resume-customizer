from pydantic import BaseModel, Field


class TailoredRole(BaseModel):
    title: str = Field(description="Role title from the candidate's resume")
    company: str = Field(description="Company name from the candidate's resume")
    period: str = Field(description="Employment dates from the candidate's resume")
    bullets: list[str] = Field(
        description="3-5 tailored bullets emphasizing relevant skills and metrics without fabricating facts"
    )


class TailoredResume(BaseModel):
    candidate_name: str = Field(description="Candidate name from the resume")
    headline: str = Field(description="Role-aligned headline tailored to the target job description")
    summary: str = Field(description="Concise 3-4 line summary aligned to the job description")
    skills_prioritized: list[str] = Field(
        description="Skills from the resume ordered by relevance to the job description"
    )
    experience: list[TailoredRole] = Field(description="Tailored work experience entries")
    jd_keyword_matches: list[str] = Field(
        description="Key terms from the job description matched in the resume"
    )
    missing_or_gap_notes: list[str] = Field(
        description="Important job description requirements not clearly evidenced in the resume"
    )
