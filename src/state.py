from typing import TypedDict, Optional

class ResumeState(TypedDict):
    resume_text: str
    job_description: str
    jd_category: str  # "Technical" or "Management"
    current_version: str
    critique_feedback: str
    score: int
    iteration_count: int
    reasoning: Optional[str] # Adding reasoning for the score
    is_valid_resume: bool
    validation_error: Optional[str]
    initial_score: Optional[int]
