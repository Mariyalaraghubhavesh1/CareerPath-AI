from app.data.careers import CAREERS

def normalize_skill(skill: str) -> str:
    return " ".join(skill.strip().lower().split())

def recommend_careers(user_skills: list[str], limit: int = 5) -> list[dict]:
    known = {normalize_skill(s) for s in user_skills if s.strip()}
    results = []
    for career in CAREERS:
        required = set(career["required_skills"])
        matched = sorted(required & known)
        missing = sorted(required - known)
        score = round(len(matched) / len(required) * 100, 1) if required else 0.0
        results.append({"career_id":career["id"],"title":career["title"],"match_score":score,
                        "matched_skills":matched,"missing_skills":missing,
                        "explanation":f"{len(matched)} of {len(required)} listed skills matched your profile."})
    return sorted(results, key=lambda item: (-item["match_score"], item["title"]))[:limit]

def analyze_skill_gap(user_skills: list[str], career_id: str) -> dict:
    career = next((c for c in CAREERS if c["id"] == career_id), None)
    if career is None:
        raise KeyError(career_id)
    known = {normalize_skill(s) for s in user_skills}
    required = set(career["required_skills"])
    matched, missing = sorted(required & known), sorted(required - known)
    score = round(len(matched) / len(required) * 100, 1) if required else 0.0
    return {"career_id":career_id,"title":career["title"],"match_score":score,
            "matched_skills":matched,"missing_skills":missing}
