from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from app.core.config import settings
from app.core.deps import get_current_user
from app.models import User
from app.services.resume import detect_skills, extract_pdf_text

router = APIRouter(prefix="/resumes", tags=["resume analysis"])


@router.post("/analyze")
async def analyze_resume(file: UploadFile = File(...), user: User = Depends(get_current_user)):
    if file.content_type != "application/pdf" or not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=415, detail="Please upload a PDF file")
    content = await file.read(settings.max_resume_bytes + 1)
    await file.close()
    if len(content) > settings.max_resume_bytes:
        raise HTTPException(status_code=413, detail="Resume exceeds the configured size limit")
    if not content.startswith(b"%PDF-"):
        raise HTTPException(status_code=415, detail="The uploaded file is not a valid PDF")
    try:
        text = extract_pdf_text(content)
    except Exception:
        raise HTTPException(status_code=400, detail="The uploaded PDF could not be read")
    if not text.strip():
        raise HTTPException(status_code=422, detail="No selectable text found. Scanned PDFs need OCR support.")
    return {
        "detected_skills": detect_skills(text),
        "note": "Review detected skills before saving them. Resume content is not stored.",
    }
