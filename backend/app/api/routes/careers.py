from fastapi import APIRouter, HTTPException
from app.data.careers import CAREERS

router = APIRouter(prefix="/careers", tags=["careers"])

@router.get("")
def list_careers():
    return CAREERS

@router.get("/{career_id}")
def get_career(career_id: str):
    career = next((c for c in CAREERS if c["id"] == career_id), None)
    if career is None:
        raise HTTPException(status_code=404, detail="Career not found")
    return career
