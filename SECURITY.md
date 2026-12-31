# CareerPath AI Security Notes

## Controls implemented

- Production startup rejects the development JWT fallback and requires `SECRET_KEY` to contain at least 32 bytes.
- Production access-token lifetime is constrained to 5–120 minutes.
- Production CORS requires explicit HTTPS origins; wildcard origins are rejected.
- Password hashing uses Argon2 through pwdlib.
- New account passwords require at least 12 characters; existing account login remains compatible.
- Authentication endpoints have a per-process limit of 10 requests per minute per client IP and endpoint.
- API responses include browser security headers; HSTS is enabled in production.
- Resume uploads are size-limited, checked for PDF filename/content type/signature, and limited to 30 pages before extraction. Resume content is not persisted.
- Frontend bearer tokens are stored in sessionStorage rather than persistent localStorage.

## Render API service configuration

Set these on the Render API service, never in source control:

- `ENVIRONMENT=production`
- `SECRET_KEY`: unique cryptographically random value, at least 32 bytes
- `CORS_ORIGINS=https://careerpath-ai-frontend-qc26.onrender.com`

The application validates the production secret at startup without printing or returning its value. A successful production deploy and healthy `/health` endpoint confirm that startup validation passed. Listing Render environment-variable names confirms only that a key exists, not the value or strength.

## Limitations and follow-up

- The rate limiter is in-process and appropriate only for the current single-instance deployment. Use a shared Redis-compatible store before scaling.
- sessionStorage reduces persistence after the browser session but remains accessible to JavaScript. A stronger future design is a same-site HttpOnly Secure cookie with CSRF protection and a coordinated frontend/backend auth migration.
- PDF signature and page-count checks are defense-in-depth, not malware scanning. Keep PyMuPDF updated and consider isolated processing for untrusted documents.
- Review database backups, least-privilege credentials, dependency alerts, and operational monitoring before handling sensitive production data.
- This is an application hardening pass, not a formal penetration test or security certification.
