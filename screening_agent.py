from pathlib import Path
import json
import pandas as pd
from resume_parser import extract_text, list_resumes
from scoring import score_candidate
from llm_analyzer import generate_reasoning

def run_screening(jd_path="data/job_description.txt", resume_dir="data/resumes"):
    jd = Path(jd_path).read_text(encoding="utf-8")
    rows = []
    for path in list_resumes(resume_dir):
        text = extract_text(str(path))
        metrics = score_candidate(jd, text)
        reasoning = generate_reasoning(
            path.stem, metrics["final_score"],
            metrics["matched_skills"], metrics["missing_skills"], text
        )
        rows.append({
            "candidate": path.stem,
            **metrics,
            "reasoning": reasoning
        })

    rows.sort(key=lambda x: x["final_score"], reverse=True)
    for i, row in enumerate(rows, 1):
        row["rank"] = i

    columns = ["rank","candidate","final_score","nlp_similarity","skills_match",
               "experience_match","education_match","matched_skills",
               "missing_skills","reasoning"]
    return pd.DataFrame(rows)[columns]

if __name__ == "__main__":
    df = run_screening()
    Path("output").mkdir(exist_ok=True)
    df.to_csv("output/ranked_candidates.csv", index=False)
    df.to_json("output/ranked_candidates.json", orient="records", indent=2)
    print(df.to_string(index=False))
