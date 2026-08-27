import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python", "machine learning", "natural language processing", "nlp",
    "data structures", "algorithms", "sql", "git", "github", "llm",
    "generative ai", "scikit-learn", "pandas", "numpy", "cloud",
    "tensorflow", "pytorch", "deep learning", "computer vision"
]

def norm(s): return re.sub(r"\s+", " ", s.lower()).strip()

def present_skills(text):
    t = norm(text)
    found = []
    for skill in SKILLS:
        if skill in t:
            found.append(skill)
    return sorted(set(found))

def skill_score(jd, resume):
    required = present_skills(jd)
    if not required:
        return 0.0, [], []
    rt = norm(resume)
    matched = [s for s in required if s in rt]
    missing = [s for s in required if s not in rt]
    return 100 * len(matched) / len(required), matched, missing

def similarity_score(jd, resume):
    docs = [norm(jd), norm(resume)]
    vec = TfidfVectorizer(stop_words="english", ngram_range=(1,2))
    matrix = vec.fit_transform(docs)
    return float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0] * 100)

def experience_score(jd, resume):
    t = norm(resume)
    years = re.findall(r"(\d+(?:\.\d+)?)\s*\+?\s*(?:years?|yrs?)", t)
    if not years:
        return 75.0
    y = max(float(x) for x in years)
    return 100.0 if y <= 2 else max(40.0, 100 - (y-2)*15)

def education_score(resume):
    t = norm(resume)
    keywords = ["b.e", "b.tech", "bachelor", "bsc", "b.sc", "m.e", "m.tech", "computer science", "electronics", "information science"]
    return 100.0 if any(k in t for k in keywords) else 50.0

def score_candidate(jd, resume):
    sim = similarity_score(jd, resume)
    skills, matched, missing = skill_score(jd, resume)
    exp = experience_score(jd, resume)
    edu = education_score(resume)
    final = 0.50*sim + 0.25*skills + 0.15*exp + 0.10*edu
    return {
        "nlp_similarity": round(sim, 2),
        "skills_match": round(skills, 2),
        "experience_match": round(exp, 2),
        "education_match": round(edu, 2),
        "final_score": round(final, 2),
        "matched_skills": ", ".join(matched),
        "missing_skills": ", ".join(missing)
    }
