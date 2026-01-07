import os
import json
from src.graph import graph
from dotenv import load_dotenv

load_dotenv()

DUMMY_RESUME = """
John Doe
Software Engineer
Skills: Python, Java, SQL
Experience:
- Worked on a web app using Django.
- Fixed bugs in Java backend.
- Wrote SQL queries for reporting.
"""

TEST_JDS = [
    {
        "role": "Senior Python Dev",
        "description": "Looking for a Senior Python Developer with 5+ years of experience in Django, FastAPI, and Cloud Architecture. Must have experience with microservices and high-scale systems."
    },
    {
        "role": "VP of Engineering",
        "description": "Seeking a VP of Engineering to lead a team of 50+. Must have experience in strategic planning, budget management, and hiring. Experience scaling teams is critical."
    },
    {
        "role": "Product Manager",
        "description": "Product Manager needed for a SaaS product. Must have experience with user research, roadmap planning, and agile methodologies."
    },
    {
        "role": "Junior Data Analyst",
        "description": "Entry level data analyst. proficiency in Excel and basic SQL required. Python is a plus."
    },
    {
        "role": "CTO",
        "description": "Chief Technology Officer to lead technical vision. Deep expertise in AI/ML, cloud infrastructure, and fundraising. Board level communication skills required."
    }
]

def run_eval():
    results = []
    print("Starting Evaluation Suite...")
    
    for item in TEST_JDS:
        print(f"Testing Role: {item['role']}...")
        initial_state = {
            "resume_text": DUMMY_RESUME,
            "job_description": item['description'],
            "current_version": DUMMY_RESUME,
            "iteration_count": 0
        }
        
        try:
            final_state = graph.invoke(initial_state)
            
            result = {
                "role": item["role"],
                "final_score": final_state.get("score"),
                "category": final_state.get("jd_category"),
                "iterations": final_state.get("iteration_count"),
                "success": final_state.get("score") > 70  # Arbitrary threshold
            }
            results.append(result)
            print(f"  -> Score: {result['final_score']}, Cat: {result['category']}")
            
        except Exception as e:
            print(f"  -> Failed: {e}")
            results.append({"role": item["role"], "error": str(e)})

    print("\nAssessment Summary:")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    run_eval()
