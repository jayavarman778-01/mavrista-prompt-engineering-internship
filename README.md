# Task 1 – Customer Support Reply Generator

## Project Overview
This project is a Python-based AI Customer Support Reply Generator. It uses prompt engineering and the Groq API (`openai/gpt-oss-120b`) to draft polite, on-brand replies to customer complaints.

## Features
- Generates customer support replies using AI.
- Supports three tones: Formal, Friendly, and Apologetic.
- Compares three prompt variations on the same customer message.
- Generates a confidence flag for output quality.
- Identifies cases requiring human review.
- Logs customer messages, prompt variations, tones, timestamps, responses, and errors to `logs.jsonl`.
- Handles empty inputs and invalid tone selections safely.

## Technologies Used
- Python
- Groq API (`openai/gpt-oss-120b`)
- `python-dotenv`
- JSONL (`logs.jsonl`)

## Project Files
- `app.py` – Main Python script to generate and log support replies.
- `requirements.txt` – Required Python packages (`groq`, `python-dotenv`).
- `logs.jsonl` – Logged prompt-response pairs and run metadata.
- `.env` – Local file storing `GROQ_API_KEY` (kept private, not uploaded to GitHub).

## How to Run
1. Install the required libraries:
   ```bash
   pip install -r requirements.txt
