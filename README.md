# AI Resume Screening Agent

An explainable resume screening agent for the Rooman 24-Hour AI Agent Challenge.

## What it does
- Reads PDF, DOCX and TXT resumes
- Extracts resume text
- Computes TF-IDF cosine similarity against a job description
- Matches job skills
- Estimates experience and education relevance
- Produces an explainable weighted score
- Ranks candidates
- Exports CSV and JSON
- Optionally uses an OpenAI model for concise evidence-based reasoning

## Scoring
Final score = 50% NLP similarity + 25% skills + 15% experience + 10% education.

The numerical ranking is deterministic; the LLM is used only to explain the result. This reduces hallucination risk.

## Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

Optional LLM configuration:
1. Copy `.env.example` to `.env`
2. Add `OPENAI_API_KEY`

Without an API key, the project still runs using deterministic explanations.

## CLI
Put a JD in `data/job_description.txt` and resumes in `data/resumes/`, then:
```bash
python screening_agent.py
```

Outputs:
- `output/ranked_candidates.csv`
- `output/ranked_candidates.json`

## Streamlit
```bash
streamlit run app.py
```

## Design tradeoffs
- TF-IDF is fast, transparent and reproducible, but it can miss semantic relationships.
- Skill matching uses a controlled vocabulary and therefore may miss unusual synonyms.
- Experience extraction is heuristic.
- LLM reasoning is optional and does not determine the numeric score.
- A production system should add stronger entity extraction, semantic embeddings, fairness testing, OCR for scanned PDFs, and human review.

## Limitations
This is a prototype for a technical challenge, not an autonomous hiring decision system. Recruiters should review candidates and validate extracted facts.

## Challenge deliverables
- Job description: `data/job_description.txt`
- Sample resumes: `data/resumes/`
- Ranked output: `output/`
- Scoring explanation: this README
