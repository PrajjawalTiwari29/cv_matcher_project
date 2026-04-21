# CV Matcher Pro - Monolithic Full-Stack App

A production-ready Gen AI system for CV parsing, redaction, and Job Description matching.

## Features
- **CV Parsing**: Extracts structured data (Name, Skills, Experience, Education) from PDF.
- **Redaction**: Automatically masks sensitive personal information for privacy.
- **Job Matching**: Scores a CV against a Job Description with detailed AI explanations.
- **Modern UI**: Sleek, SaaS-style dashboard built with React and Tailwind CSS.

## Quick Start (Local Run)

### 1. Prerequisites
- Python 3.10+
- Node.js & npm
- [Ollama](https://ollama.com/) running locally with `llama3` model (or as configured in `.env`).

### 2. Install Dependencies
```bash
# Backend
pip install -r requirements.txt

# Frontend
cd frontend
npm install
```

### 3. Build & Run
To run as a monolithic application (FastAPI serving the frontend):

```bash
# 1. Build the frontend
cd frontend
npm run build
cd ..

# 2. Start the FastAPI server
python main.py
```
The application will be available at `http://localhost:8085`.

## API Documentation
Once the server is running, visit `http://localhost:8085/docs` for interactive Swagger documentation.

### Example Request: CV Parsing
**Endpoint**: `POST /api/v1/resumes/process`
**Payload**: `file` (PDF)

### Example Request: JD Matching
**Endpoint**: `POST /api/v1/jobs/match/pdf`
**Payload**: `cv_file` (PDF), `jd_text` (String)

## Architecture
- **Backend**: FastAPI (Python)
- **Frontend**: React + Vite + Tailwind CSS
- **AI**: Ollama / Llama3 (Generative AI)
- **Serving**: Monolithic structure (FastAPI serves built static files from `frontend/dist`)
