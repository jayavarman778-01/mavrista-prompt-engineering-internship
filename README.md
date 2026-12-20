# Task 2: Resume Screener

A Python CLI tool that screens a candidate resume against a job description using the Groq API (`openai/gpt-oss-120b`), outputs structured JSON evaluation results, and logs every run to `logs.jsonl`.

## Features
- Compares a resume against a job description
- Returns strict JSON output with:
  - `candidate_name`
  - `match_score` (0–100)
  - `strengths`
  - `missing_skills`
  - `recommendation` (`Strong Yes` / `Maybe` / `No`)
  - `interview_questions` (3 tailored questions)
- Logs every screening result with timestamp and model metadata to `logs.jsonl`

## Setup & Run
1. Install dependencies:
   ```powershell
   python -m pip install -r task2_resume_screener\requirements.txt