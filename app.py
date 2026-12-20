import json
import os
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

MODEL_NAME = "openai/gpt-oss-120b"
LOG_FILE = Path(__file__).parent / "logs.jsonl"

SAMPLE_JD = """
Role: Junior Python & AI Intern
Requirements:
- Python fundamentals, file handling, JSON/JSONL
- Prompt engineering & LLM API usage
- Basic Git/GitHub workflow
- Good communication skills
"""

SAMPLE_RESUME = """
Name: Karthik R
Skills: Python, Java (OOP), basic SQL, VS Code, 24-hour hackathon teamwork.
Experience: Built a CLI support reply generator using Groq API and logged outputs to JSONL.
"""


def screen_resume(client: Groq, job_description: str, resume_text: str) -> dict:
    prompt = f"""
You are a technical recruiter screening a resume against a job description.
Return ONLY valid JSON with these exact keys:
- candidate_name (string)
- match_score (integer 0 to 100)
- strengths (list of strings)
- missing_skills (list of strings)
- recommendation ("Strong Yes", "Maybe", or "No")
- interview_questions (list of 3 short strings)

Job Description:
{job_description}

Resume:
{resume_text}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0.2,
        messages=[
            {"role": "system", "content": "Output strictly valid JSON without markdown fences."},
            {"role": "user", "content": prompt},
        ],
    )

    raw_text = response.choices[0].message.content.strip()
    try:
        parsed = json.loads(raw_text)
    except json.JSONDecodeError:
        parsed = {"raw_output": raw_text, "parse_error": True}

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "model": MODEL_NAME,
        "result": parsed,
    }
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

    return parsed


def main() -> None:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY missing. Add it to .env before running.")

    client = Groq(api_key=api_key)
    result = screen_resume(client, SAMPLE_JD, SAMPLE_RESUME)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()