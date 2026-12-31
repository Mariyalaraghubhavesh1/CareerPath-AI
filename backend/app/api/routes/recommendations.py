from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.deps import get_current_user
from app.database import get_db
from app.models import User, UserSkill
from app.services.matching import analyze_skill_gap, recommend_careers

router = APIRouter(tags=["recommendations"])

def _skills(db: Session, user_id: int) -> list[str]:
    return list(db.scalars(select(UserSkill.skill_name).where(UserSkill.user_id == user_id)).all())

@router.get("/recommendations")
def get_recommendations(limit: int = 5, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if limit < 1 or limit > 20:
        raise HTTPException(status_code=422, detail="limit must be between 1 and 20")
    return {"recommendations": recommend_careers(_skills(db, user.id), limit)}

@router.get("/skill-gaps/{career_id}")
def get_skill_gap(career_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    try:
        return analyze_skill_gap(_skills(db, user.id), career_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Career not found")
