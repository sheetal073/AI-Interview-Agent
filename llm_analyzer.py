import os
from dotenv import load_dotenv

load_dotenv()

def generate_reasoning(name, score, matched, missing, resume_text):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        strengths = ", ".join(matched) if matched else "limited matching skills"
        gaps = ", ".join(missing) if missing else "no major skill gaps detected"
        return f"Strongest evidence: {strengths}. Main gaps: {gaps}. Final relevance score: {score:.2f}/100."

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        prompt = f"""You are a recruitment analysis assistant.
Candidate: {name}
Score: {score:.2f}/100
Matched skills: {matched}
Missing skills: {missing}
Resume:
{resume_text[:12000]}

Give a concise, evidence-based hiring summary in 3 sentences.
Do not invent experience, education, skills, or facts."""
        response = client.chat.completions.create(
            model=model,
            messages=[{"role":"user","content":prompt}],
            temperature=0.1,
        )
        return response.choices[0].message.content.strip()
    except Exception as exc:
        return f"Deterministic analysis used because LLM explanation was unavailable: {exc}"
