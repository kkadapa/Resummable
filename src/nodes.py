from typing import Literal
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import os

from src.state import ResumeState

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

# --- Pydantic Models for Structured Output ---

class JDCategory(BaseModel):
    category: Literal["Technical", "Management"] = Field(
        ..., description="The category of the job description."
    )

class Critique(BaseModel):
    feedback: str = Field(..., description="Specific feedback to improve the resume.")

class RefinedResume(BaseModel):
    refined_content: str = Field(..., description="The rewritten resume content.")

class Score(BaseModel):
    score: int = Field(..., description="A score from 0 to 100.")
    reasoning: str = Field(..., description="Reasoning for the score.")

class ValidationResult(BaseModel):
    is_valid: bool = Field(..., description="True if the document is a resume, False otherwise.")
    reason: str = Field(..., description="Reason why it is or is not a resume.")

# --- Nodes ---

def validator_node(state: ResumeState):
    """Checks if the document is actually a resume."""
    print("--- VALIDATOR NODE ---")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert document classifier. Your job is to determine if the input text is a valid resume or CV. Check for standard resume sections like Experience, Education, Skills, and Contact Info.\n\n"
                   "If the document is a cheat sheet, a blog post, a tutorial, or random text, mark it as invalid.\n"
                   "Be strict. If you are unsure, mark it as invalid."),
        ("user", "Document Text:\n\n{resume}")
    ])
    chain = prompt | llm.with_structured_output(ValidationResult)
    result = chain.invoke({"resume": state["resume_text"]})
    
    return {
        "is_valid_resume": result.is_valid,
        "validation_error": result.reason if not result.is_valid else None
    }


def router_node(state: ResumeState):
    """Classifies the JD as Technical or Management."""
    print("--- ROUTER NODE ---")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert HR recruiter. Classify the following Job Description into 'Technical' (engineering, data, IC roles) or 'Management' (VP, Director, Lead)."),
        ("user", "Job Description:\n\n{jd}")
    ])
    chain = prompt | llm.with_structured_output(JDCategory)
    result = chain.invoke({"jd": state["job_description"]})
    return {"jd_category": result.category}

def tech_critic_node(state: ResumeState):
    """Critiques resume based on technical requirements."""
    print("--- TECH CRITIC NODE ---")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Senior Technical Recruiter. Critique the resume against the JD. Focus on hard skills, tech stack matching, engineering impact, and quantifiable results. Be harsh and specific."),
        ("user", "Job Description:\n\n{jd}\n\nCurrent Resume:\n\n{resume}")
    ])
    chain = prompt | llm.with_structured_output(Critique)
    result = chain.invoke({"jd": state["job_description"], "resume": state["current_version"]})
    return {"critique_feedback": result.feedback}

def leadership_critic_node(state: ResumeState):
    """Critiques resume based on leadership requirements."""
    print("--- LEADERSHIP CRITIC NODE ---")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an Executive Recruiter. Critique the resume against the JD. Focus on strategy, team leadership, ROI, cross-functional influence, and business impact."),
        ("user", "Job Description:\n\n{jd}\n\nCurrent Resume:\n\n{resume}")
    ])
    chain = prompt | llm.with_structured_output(Critique)
    result = chain.invoke({"jd": state["job_description"], "resume": state["current_version"]})
    return {"critique_feedback": result.feedback}

def rewriter_node(state: ResumeState):
    """Rewrites the resume based on critique."""
    print(f"--- REWRITTER NODE (Iteration {state.get('iteration_count', 0) + 1}) ---")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Professional Resume Writer. Rewrite the resume to address the following critique. Improve clarity, impact, and alignment with the JD. Do not make up facts, but polish the phrasing."),
        ("user", "Critique:\n{critique}\n\nCurrent Resume:\n{resume}")
    ])
    chain = prompt | llm.with_structured_output(RefinedResume)
    result = chain.invoke({"critique": state["critique_feedback"], "resume": state["current_version"]})
    
    return {
        "current_version": result.refined_content,
        "iteration_count": state.get("iteration_count", 0) + 1
    }

def scorer_node(state: ResumeState):
    """Scores the resume against the JD."""
    print("--- SCORER NODE ---")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a very strict Hiring Manager. Evaluate the resume against the JD.\n\n"
                   "Scoring Rubric:\n"
                   "- 0-40: Missing key skills, irrelevant experience, or poor formatting.\n"
                   "- 41-60: Has basic requirements but lacks depth or specific impact.\n"
                   "- 61-80: Strong match, good experience, but could be clearer on ROI/Impact.\n"
                   "- 81-90: Excellent match, quantifiable results, tailored to the JD.\n"
                   "- 91-100: Perfect unicorn candidate. Rarely give this score.\n\n"
                   "Be critical. Do not inflate scores. Give a score (0-100) and reasoning."),
        ("user", "Job Description:\n{jd}\n\nResume:\n{resume}")
    ])
    chain = prompt | llm.with_structured_output(Score)
    result = chain.invoke({"jd": state["job_description"], "resume": state["current_version"]})
    print(f"Score: {result.score}")
    
    # Track initial score if it's the first iteration
    updates = {
        "score": result.score, 
        "reasoning": result.reasoning
    }
    
    if state.get("iteration_count", 0) == 0:
        updates["initial_score"] = result.score
        
    return updates
