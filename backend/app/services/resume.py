import fitz

KNOWN_SKILLS = {
    "python","sql","excel","pandas","numpy","scikit-learn","machine learning",
    "deep learning","nlp","natural language processing","computer vision","opencv",
    "fastapi","django","git","data visualization","statistics","java","c++",
    "javascript","react","docker","aws",
}

def extract_pdf_text(content: bytes) -> str:
    with fitz.open(stream=content, filetype="pdf") as document:
        if document.page_count > 30:
            raise ValueError("PDF contains too many pages")
        return "\n".join(page.get_text() for page in document)

def detect_skills(text: str) -> list[str]:
    lowered = text.lower()
    return sorted(skill for skill in KNOWN_SKILLS if skill in lowered)
