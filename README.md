# Resume Optimizer Agent

A production-ready agentic workflow designed to critique and rewrite resumes based on specific job descriptions. Built with **LangGraph**, **FastAPI**, and a modern **React** frontend.

![Project Status](https://img.shields.io/badge/status-active-success.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![React](https://img.shields.io/badge/react-18+-61dafb.svg)

![Resummable Demo](Resummable.png)

## 🏗 Architecture

The core of the application is a stateful graph orchestrated by **LangGraph**. It follows a cyclic workflow to iteratively improve the resume.

### The Graph (`src/graph.py`)
1.  **Router Node**: Analyzes the JD to classify it as "Technical" or "Management".
2.  **Critic Nodes**: 
    *   *TechCritic*: Focuses on hard skills, stack matching, and engineering impact.
    *   *LeadershipCritic*: Focuses on ROI, strategy, and team leadership.
3.  **Rewriter Node**: Takes the critique and rewrites resume sections to better align with the JD.
4.  **Scorer Node**: Evaluates the new version (0-100 score).
5.  **Loop Logic**: If Score > 90 OR Iterations > 5 -> **END**. Else -> Loop back to **Critic**.

### Tech Stack
*   **Orchestration**: LangGraph (StateGraph)
*   **LLM Interface**: LangChain (ChatGroq / Llama-3.3-70b)
*   **Validation**: Pydantic (Structured Output)
*   **Backend**: FastAPI, Uvicorn
*   **Frontend**: React, Vite, TailwindCSS, Framer Motion

## 🚀 Getting Started

### Prerequisites
*   Python 3.10+
*   Node.js 16+
*   Groq API Key

### 1. Backend Setup

```bash
# Clone the repository
git clone <repo-url>
cd Resummable

# Create virtual env
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure Environment
cp .env.example .env
# Add your GROQ_API_KEY to .env
```

To run the API server:
```bash
python server.py
# Server runs on http://localhost:8000
```

To run the CLI version:
```bash
python main.py --resume path/to/resume.pdf --jd path/to/jd.txt
```

### 2. Frontend Setup

Open a new terminal:
```bash
cd web

# Install dependencies
npm install

# Run development server
npm run dev
# App runs on http://localhost:5173
```

## 📂 Project Structure

```
.
├── main.py                 # CLI Entry Point
├── server.py               # FastAPI Backend
├── requirements.txt        # Python Dependencies
├── .env.example            # Environment Variables
├── src/
│   ├── state.py            # TypedDict State Definitions
│   ├── nodes.py            # LangChain Nodes (Router, Critics, Rewriter)
│   └── graph.py            # LangGraph Workflow Construction
├── tests/
│   └── eval_suite.py       # Evaluation Script for different JDs
└── web/                    # React Frontend
    ├── src/
    │   ├── api.js          # Axios API Client
    │   ├── App.jsx         # Main Component
    │   └── components/     # UI Components (Header, Input, Results)
    └── tailwind.config.js  # Styling Config
```

## 🧪 Evaluation

Run the evaluation suite to test the agent against 5 distinct personas (Junior, Senior, Exec, etc.):

```bash
python tests/eval_suite.py
```

## 🎨 Design

The frontend features a dark-mode, "Dribbble-like" aesthetic using:
*   **Glassmorphism** effects (white transparency, blurs)
*   **Framer Motion** for smooth entrance animations
*   **TailwindCSS** for rapid, utility-first styling
*   **Lucide React** for clean iconography

---
*Built by Antigravity*
