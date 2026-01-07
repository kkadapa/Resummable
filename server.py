from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn
import shutil
import os
from langchain_community.document_loaders import PyPDFLoader
from src.graph import graph

app = FastAPI(title="Resume Optimizer API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For dev only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class OptimizeRequest(BaseModel):
    jd_text: str

@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    jd_text: str = Form(...)
):
    try:
        # Save uploaded file temporarily
        temp_file_path = f"temp_{resume.filename}"
        with open(temp_file_path, "wb") as buffer:
            shutil.copyfileobj(resume.file, buffer)
        
        # Load PDF content
        try:
            loader = PyPDFLoader(temp_file_path)
            docs = loader.load()
            resume_text = "\n".join([d.page_content for d in docs])
        finally:
            # Clean up temp file
            if os.path.exists(temp_file_path):
                os.remove(temp_file_path)
        
        # Run Graph
        initial_state = {
            "resume_text": resume_text,
            "job_description": jd_text,
            "current_version": resume_text,
            "iteration_count": 0
        }
        
        final_state = graph.invoke(initial_state)
        
        # Check validation
        if final_state.get("is_valid_resume") is False:
             return {
                "error": "Invalid Document",
                "message": final_state.get("validation_error", "The uploaded document does not appear to be a valid resume.")
            }

        return {
            "score": final_state.get("score"),
            "initial_score": final_state.get("initial_score"),
            "category": final_state.get("jd_category"),
            "iteration_count": final_state.get("iteration_count"),
            "refined_resume": final_state.get("current_version"),
            "reasoning": final_state.get("reasoning")
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)
