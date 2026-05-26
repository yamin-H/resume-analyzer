# Resume Analyzer

An AI-powered resume analyzer built with LangChain and Groq.
Analyzes resumes against job descriptions and answers follow-up questions.

## What it does
- Analyzes your resume against a job description
- Returns a match score, strengths, missing skills, and suggestions
- Remembers the analysis context for follow-up questions

## Tech Stack
- LangChain
- Groq (llama-3.3-70b-versatile)
- Streamlit
- Pydantic

## Setup
1. Clone the repository
2. Create a virtual environment
   python -m venv venv
   venv\Scripts\activate
3. Install dependencies
   pip install -r requirements.txt
4. Create a .env file and add your Groq API key
   GROQ_API_KEY=your_key_here
5. Run the app
   streamlit run main.py