from fastapi import APIRouter, Depends
from sqlalchemy import delete, select
from sqlalchemy.orm import Session
from app.core.deps import get_current_user
from app.database import get_db
from app.models import User, UserSkill
from app.schemas import SkillsResponse, SkillsUpdate

router = APIRouter(prefix="/profile", tags=["profile"])

@router.put("/skills", response_model=SkillsResponse)
def replace_skills(payload: SkillsUpdate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    cleaned = sorted({s.strip().lower() for s in payload.skills if s.strip()})
    db.execute(delete(UserSkill).where(UserSkill.user_id == user.id))
    db.add_all([UserSkill(user_id=user.id, skill_name=skill) for skill in cleaned])
    db.commit()
    return {"skills": cleaned}

@router.get("/skills", response_model=SkillsResponse)
def get_skills(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    skills = db.scalars(select(UserSkill.skill_name).where(UserSkill.user_id == user.id)).all()
    return {"skills": list(skills)}
