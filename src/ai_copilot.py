import os
import re
from pathlib import Path
import streamlit as st

try:
    from google import genai
except Exception as import_err:
    genai = None
    _GENAI_IMPORT_ERR = str(import_err)
else:
    _GENAI_IMPORT_ERR = ""

def _read_key_from_toml() -> str:
    toml_path = Path(".streamlit") / "secrets.toml"
    if not toml_path.exists():
        return ""
    try:
        raw = toml_path.read_text(encoding="utf-8-sig")
        match = re.search(r'GEMINI_API_KEY\s*=\s*["\']([^"\']+)["\']', raw)
        return match.group(1).strip() if match else ""
    except Exception:
        return ""

def get_gemini_client():
    api_key = ""
    try:
        api_key = str(st.secrets.get("GEMINI_API_KEY", "")).strip()
    except Exception:
        pass
    if not api_key:
        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        api_key = _read_key_from_toml()

    if genai is None:
        return None, f"⚠️ `google-genai` package error: {_GENAI_IMPORT_ERR}"
    if not api_key or "YAHAN_APNI" in api_key:
        return None, "⚠️ `GEMINI_API_KEY` is missing or still has placeholder text in `.streamlit/secrets.toml`."
    try:
        return genai.Client(api_key=api_key), ""
    except Exception as exc:
        return None, f"⚠️ Gemini client init failed: {exc}"

def generate_ai_rewrite_and_cover_letter(resume_text: str, job_description: str, target_role: str) -> str:
    client, err = get_gemini_client()
    if client is None:
        return err

    jd_context = job_description.strip() if job_description.strip() else f"Target Role: {target_role}"
    prompt = f"""
You are an expert ATS Resume Coach and Technical Recruiter.
Analyze the candidate's resume and target role/job description below.

RESUME:
{resume_text[:4500]}

TARGET ROLE / JOB DESCRIPTION:
{jd_context[:2500]}

Provide a clear, well-structured response in Markdown with these exact 3 sections:
### 1. Rewritten ATS-Optimized Professional Summary
(Write a punchy 3-line summary tailored to the target role.)

### 2. Upgraded High-Impact Bullet Points
(Pick 4 weak or generic lines from the resume and rewrite them using strong action verbs and quantifiable impact placeholders like [X%] or [N users].)

### 3. Tailored Recruiter Cover Letter / Cold Email
(Write a concise, ready-to-send 150-word cover letter or LinkedIn cold message.)
"""
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )
        return response.text or "No response generated."
    except Exception as exc:
        return f"⚠️ AI generation failed: {exc}"

def generate_interview_questions(resume_text: str, target_role: str) -> str:
    client, err = get_gemini_client()
    if client is None:
        return err

    prompt = f"""
You are a Senior Hiring Manager interviewing a candidate for the role of **{target_role}**.
Based on the candidate's resume below, generate **5 realistic interview questions** (3 technical/project-specific questions referencing their actual projects/skills, and 2 behavioral/problem-solving questions).

RESUME:
{resume_text[:4000]}

Format as a clean numbered list (1 to 5). Keep questions direct and specific.
"""
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )
        return response.text or "Could not generate questions."
    except Exception as exc:
        return f"⚠️ AI generation failed: {exc}"

def evaluate_interview_answer(question_or_context: str, user_answer: str, target_role: str) -> str:
    client, err = get_gemini_client()
    if client is None:
        return err

    prompt = f"""
You are a Senior Hiring Manager for **{target_role}**.
Evaluate the candidate's interview answer below.

INTERVIEW QUESTIONS / CONTEXT:
{question_or_context[:2000]}

CANDIDATE'S ANSWER:
{user_answer[:2500]}

Provide feedback in Markdown:
- **Score:** X / 10
- **What Worked Well:** (1-2 short bullet points)
- **What to Improve:** (1-2 short bullet points)
- **Sample Strong Answer:** (A concise, high-scoring version of their answer)
"""
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )
        return response.text or "Could not evaluate answer."
    except Exception as exc:
        return f"⚠️ AI evaluation failed: {exc}"

