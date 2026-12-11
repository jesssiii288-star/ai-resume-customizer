from io import BytesIO
from pathlib import Path
from docx import Document
from pypdf import PdfReader


def extract_resume_text(file_bytes: bytes, filename: str) -> str:
    ext = Path(filename).suffix.lower()

    if ext == ".pdf":
        reader = PdfReader(BytesIO(file_bytes))
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages).strip()

    if ext == ".docx":
        doc = Document(BytesIO(file_bytes))
        paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
        return "\n".join(paragraphs).strip()

    if ext in {".txt", ".md"}:
        return file_bytes.decode("utf-8", errors="replace").strip()

    raise ValueError(f"Unsupported file type: {ext}. Use .pdf, .docx, .txt, or .md.")
