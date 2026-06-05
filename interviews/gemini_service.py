from google import genai
from google.genai import types
import os
import json

client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))


def generate_questions(job_role):
    prompt = f"""You are a senior technical interviewer at a top tech company.
Generate 5 interview questions for a {job_role} position.
Mix behavioral and technical questions. Make them realistic and challenging.
Return a JSON array of exactly 5 strings."""

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type='application/json'
        )
    )
    return json.loads(response.text)


def evaluate_answer(question, answer):
    prompt = f"""You are a senior technical interviewer evaluating a candidate's answer.

Question: {question}
Candidate answer: {answer}

Return a JSON object with these keys:
- score (integer 1-10)
- feedback (string, 2-3 sentences)
- ideal_answer (string)"""

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type='application/json'
        )
    )
    return json.loads(response.text)