from app.services.matching import analyze_skill_gap, recommend_careers

def test_recommendations_rank_matching_career_first():
    results = recommend_careers(["python","sql","fastapi","git","testing","api design"])
    assert results[0]["career_id"] == "backend-developer"
    assert results[0]["match_score"] == 100.0

def test_skill_gap_reports_missing_skills():
    result = analyze_skill_gap(["python","sql"], "data-analyst")
    assert result["matched_skills"] == ["python","sql"]
    assert "pandas" in result["missing_skills"]
    assert result["match_score"] == 33.3

def test_skill_matching_is_case_insensitive():
    results = recommend_careers(["PYTHON","SQL"])
    analyst = next(item for item in results if item["career_id"] == "data-analyst")
    assert "python" in analyst["matched_skills"]
