# CareerPath AI

AI-powered career guidance and skill recommendation platform built with Python and FastAPI. It helps students and early-career professionals explore career paths, identify skill gaps, and review skills extracted from PDF resumes.

## Current implementation — v0.1

- FastAPI REST API with interactive OpenAPI/Swagger documentation
- User registration and JWT-based login
- User skill profile endpoints
- Starter career catalogue
- Explainable baseline career matching and skill-gap analysis
- PDF text extraction and keyword-based skill detection
- SQLite local database; PostgreSQL connection supported through `DATABASE_URL`
- Pytest unit tests for matching logic

**Important:** Career matching currently uses transparent skill overlap against a small starter catalogue. It is not yet a trained ML prediction model, and its percentage is not a probability of employment or job success. Resume skill extraction is keyword-based and should be reviewed by the user.

## Frontend

A responsive React + TypeScript dashboard is included in `frontend/` with registration/login, skills management, career matches, skill-gap views, and PDF resume analysis UI.

Run it in a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Set `VITE_API_URL` in a local frontend `.env` file if the API is not at `http://127.0.0.1:8000`.

## Repository structure

```text
CareerPath-AI/
├── backend/
│   ├── app/
│   │   ├── api/routes/
│   │   ├── core/
│   │   ├── data/
│   │   ├── services/
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── main.py
│   ├── tests/
│   ├── requirements.txt
│   └── .env.example
├── frontend/README.md
├── .gitignore
└── LICENSE
```

## Run locally

Requirements: Python 3.11 or later.

```bash
cd backend
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.venv\\Scripts\\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install and run:

```bash
pip install -r requirements.txt
# Copy .env.example to .env and set a strong SECRET_KEY
uvicorn app.main:app --reload
```

Open:
- API health: http://127.0.0.1:8000/health
- Swagger docs: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

The app creates database tables at startup. Local default: `sqlite:///./careerpath.db`.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/auth/register` | Register an account |
| POST | `/api/v1/auth/login` | Obtain a bearer token |
| GET | `/api/v1/careers` | List career profiles |
| GET | `/api/v1/careers/{career_id}` | View a career |
| PUT | `/api/v1/profile/skills` | Replace the signed-in user's skills |
| GET | `/api/v1/profile/skills` | Read the signed-in user's skills |
| GET | `/api/v1/recommendations` | Rank careers for the current user |
| GET | `/api/v1/skill-gaps/{career_id}` | View matched and missing skills |
| POST | `/api/v1/resumes/analyze` | Extract PDF text and detect skills |

### Example workflow

1. Register using `POST /api/v1/auth/register`.
2. Log in using `POST /api/v1/auth/login` with email and password.
3. In Swagger, click **Authorize** and enter the returned access token as a bearer token.
4. Save skills using `PUT /api/v1/profile/skills`.
5. Request `GET /api/v1/recommendations`.
6. Inspect missing skills with `GET /api/v1/skill-gaps/{career_id}`.

## Tests

From the `backend` directory:

```bash
pytest -q
```

## Security and privacy

- Change `SECRET_KEY` to a long random value outside local development.
- Use HTTPS in deployment and configure CORS to only trusted frontend origins.
- Never commit `.env`, real resumes, credentials, or access tokens.
- Resume PDF content is processed in memory and is not stored by this API.
- Resume uploads have a configurable size limit. Scanned image-only PDFs currently need OCR, which is not implemented.
- Add rate limiting, email verification, password reset, database migrations, malware scanning, retention controls, and production security review before public launch.

## Roadmap

- [ ] React + TypeScript user interface
- [ ] PostgreSQL production setup and Alembic migrations
- [ ] Curated, versioned career and skill dataset with references
- [ ] ML model training, evaluation, bias checks, and model card
- [ ] Improved resume parsing and NLP pipeline
- [ ] Verified learning-resource recommendations
- [ ] Job opportunity integration using permitted APIs
- [ ] CI workflow, integration tests, Docker, deployment, and monitoring

## License

Distributed under the MIT License. See [LICENSE](LICENSE).
