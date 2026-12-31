# CareerPath AI

AI-powered career guidance and skill recommendation platform built with Python, FastAPI, React, and TypeScript. It helps students and early-career professionals explore career paths, identify skill gaps, and review skills extracted from PDF resumes.

## Current implementation — v0.1

- FastAPI REST API with interactive OpenAPI/Swagger documentation
- User registration and JWT-based login
- Argon2 password hashing and production JWT configuration validation
- Per-process authentication rate limiting and browser security headers
- User skill profile endpoints and a starter career catalogue
- Explainable baseline career matching and skill-gap analysis
- PDF text extraction with file size, signature, and page-count checks
- React + TypeScript responsive dashboard
- GitHub Actions backend tests, frontend build checks, dependency audits, and Dependabot update monitoring

**Important:** Career matching currently uses transparent skill overlap against a small starter catalogue. It is not a trained ML prediction model, and its percentage is not a probability of employment or job success. Resume skill extraction is keyword-based and should be reviewed by the user.

## Live application

- Frontend: https://careerpath-ai-frontend-qc26.onrender.com
- Backend health: https://careerpath-ai-api-k7jl.onrender.com/health
- API documentation: https://careerpath-ai-api-k7jl.onrender.com/docs

Both services currently use Render's Free plan. Free web services may sleep when idle.

## Security and data limitations

See SECURITY.md for the security controls and deployment checklist.

- Production startup rejects the development JWT fallback, short secrets, invalid token lifetimes, and wildcard/non-HTTPS CORS origins.
- Passwords are hashed with Argon2; new account passwords require at least 12 characters.
- Authentication endpoints have an in-process rate limit. This is not a distributed limiter.
- The frontend stores bearer tokens in sessionStorage, not localStorage. This reduces persistence but does not protect tokens from JavaScript running in the page.
- Resume files are processed in memory, size-limited, checked as PDFs, and not persisted by the API.
- **Important Render Free limitation:** the current Render API service does not have a configured DATABASE_URL; it therefore uses the SQLite default. Render Free web services do not provide durable local filesystem storage. Account and skill data may be lost after a restart, redeploy, or instance replacement. Do not use real sensitive personal data until a durable database and backup strategy are configured.
- A formal penetration test, external security review, and end-to-end browser acceptance test have not been completed.

## Run locally

Requirements: Python 3.11 or later and Node.js 20 or later.

Backend: create and activate a virtual environment in backend/, install requirements.txt, copy .env.example to .env, set a unique random SECRET_KEY, then run uvicorn app.main:app --reload.

Frontend: in a second terminal, enter frontend/, run npm install, then npm run dev.

Set VITE_API_URL in a local frontend .env file if the API is not at http://127.0.0.1:8000.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/v1/auth/register | Register an account |
| POST | /api/v1/auth/login | Obtain a bearer token |
| GET | /api/v1/careers | List career profiles |
| GET | /api/v1/careers/{career_id} | View a career |
| PUT | /api/v1/profile/skills | Replace the signed-in user's skills |
| GET | /api/v1/profile/skills | Read the signed-in user's skills |
| GET | /api/v1/recommendations | Rank careers for the current user |
| GET | /api/v1/skill-gaps/{career_id} | View matched and missing skills |
| POST | /api/v1/resumes/analyze | Extract PDF text and detect skills |

## Tests

Backend: from backend/, run pytest -q.
Frontend: from frontend/, run npm install, npm run build, and npm audit --audit-level=high.

## Roadmap

- [ ] Durable PostgreSQL database and automated backups
- [ ] Alembic database migrations
- [ ] HttpOnly Secure cookie authentication with CSRF protection
- [ ] Email verification and password reset
- [ ] Shared rate limiting before horizontal scaling
- [ ] Curated, versioned career and skill dataset with references
- [ ] ML model training, evaluation, bias checks, and model card
- [ ] Improved resume parsing and NLP pipeline
- [ ] Verified learning-resource recommendations
- [ ] Formal penetration test and privacy review

## License

Distributed under the MIT License. See LICENSE.