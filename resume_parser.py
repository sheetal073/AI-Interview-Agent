from pathlib import Path
import fitz
from docx import Document

def extract_text(path: str) -> str:
    p = Path(path)
    suffix = p.suffix.lower()
    if suffix == ".pdf":
        doc = fitz.open(path)
        return "\n".join(page.get_text() for page in doc).strip()
    if suffix == ".docx":
        doc = Document(path)
        return "\n".join(x.text for x in doc.paragraphs).strip()
    if suffix in {".txt", ".md"}:
        return p.read_text(encoding="utf-8", errors="ignore").strip()
    raise ValueError(f"Unsupported file type: {suffix}")

def list_resumes(folder: str):
    allowed = {".pdf", ".docx", ".txt", ".md"}
    return sorted(p for p in Path(folder).iterdir() if p.is_file() and p.suffix.lower() in allowed)
