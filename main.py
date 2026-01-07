import argparse
import os
from langchain_community.document_loaders import PyPDFLoader
from src.graph import graph
from dotenv import load_dotenv

load_dotenv()

def load_pdf(path: str) -> str:
    loader = PyPDFLoader(path)
    docs = loader.load()
    return "\n".join([d.page_content for d in docs])

def main():
    parser = argparse.ArgumentParser(description="Resume Optimizer Agent")
    parser.add_argument("--resume", required=True, help="Path to the PDF resume.")
    parser.add_argument("--jd", required=True, help="Path to the Job Description text file or raw string.")
    
    args = parser.parse_args()

    # Load Resume
    if not os.path.exists(args.resume):
        print(f"Error: Resume file not found at {args.resume}")
        return
    
    resume_text = load_pdf(args.resume)

    # Load JD
    if os.path.exists(args.jd):
        with open(args.jd, "r") as f:
            jd_text = f.read()
    else:
        jd_text = args.jd

    print("Starting optimization cycle...")
    initial_state = {
        "resume_text": resume_text,
        "job_description": jd_text,
        "current_version": resume_text,
        "iteration_count": 0
    }

    # Run the graph
    final_state = graph.invoke(initial_state)

    print("\n" + "="*50)
    print("OPTIMIZATION COMPLETE")
    print("="*50)
    print(f"Final Score: {final_state.get('score')}")
    print(f"Category: {final_state.get('jd_category')}")
    print(f"Iterations: {final_state.get('iteration_count')}")
    print("="*50)
    print("FINAL RESUME VERSION:")
    print(final_state.get("current_version"))
    print("="*50)

if __name__ == "__main__":
    main()
