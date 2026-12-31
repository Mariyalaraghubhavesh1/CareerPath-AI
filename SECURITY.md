# CareerPath AI Security Notes

## Controls implemented

- Production startup rejects the development JWT fallback and requires SECRET_KEY to contain at least 32 bytes.
- Production access-token lifetime is constrained to 5–120 minutes.
- Production CORS requires explicit HTTPS origins; wildcard origins are rejected.
- Production startup rejects SQLite and requires PostgreSQL.
- PostgreSQL URLs from Supabase are normalized to the installed psycopg v3 driver.
- Password hashing uses Argon2 through pwdlib.
- New account passwords require at least 12 characters; existing account login remains compatible.
- Authentication endpoints have a per-process limit of 10 requests per minute per client IP and endpoint.
- API responses include browser security headers; HSTS is enabled in production.
- Resume uploads are size-limited, checked for PDF filename/content type/signature, and limited to 30 pages before extraction. Resume content is not persisted.
- Frontend bearer tokens are stored in sessionStorage rather than persistent localStorage.
- A /ready endpoint checks database connectivity without exposing connection details.

## Supabase Free configuration

1. Create a Supabase project on the Free plan.
2. In Supabase Project Settings → Database, obtain the connection string. Prefer the Session pooler URI if the Render service cannot use a direct IPv6 connection. Keep the URI private.
3. Set Render API service environment variable DATABASE_URL to that connection string. Do not commit it to GitHub, paste it into chat, or place it in frontend variables.
4. Set ENVIRONMENT=production, SECRET_KEY to a unique random value of at least 32 bytes, and CORS_ORIGINS to the exact HTTPS frontend origin.
5. Deploy the backend and verify /ready returns HTTP 200 with database=connected.
6. Register a disposable test account, verify login and saved skills across a backend restart, then remove the test account using a controlled database operation.

The API accepts Supabase postgresql:// and postgres:// connection string formats and uses psycopg v3. Production startup refuses SQLite.

## Supabase Free limitations — not production-grade guarantees

- Supabase Free projects may pause after one week of inactivity and require manual restoration.
- Free plan includes limited database size and compute; check current quotas in the Supabase dashboard.
- Automated daily backups and point-in-time recovery are not included on the Free plan. Maintain independent backups before relying on user data.
- Free projects have no uptime SLA. A paused project or quota exhaustion can make the application unavailable.
- Connection pooling and database connection limits must be respected. This API uses a deliberately small SQLAlchemy pool.
- Do not store sensitive personal data, confidential resumes, or data requiring guaranteed availability on this tier.
- The free service is suitable for a learning project, demo, and low-risk prototype, not a business-critical production service.

## Remaining production work

- Add Alembic migrations; current Base.metadata.create_all is only a starter bootstrap and is not a safe schema migration strategy.
- Add a verified backup/restore process and retention policy.
- Add distributed rate limiting before running multiple API instances.
- Migrate bearer tokens from sessionStorage to Secure, HttpOnly cookies with CSRF protection.
- Add email verification, password reset, account deletion, and privacy/data-retention workflows.
- Add end-to-end tests, load tests, dependency update review, and independent penetration testing.
- Review Supabase Row Level Security if any client-side Supabase access is introduced. The current backend should access PostgreSQL using a server-only database credential.

## Render service configuration

Set these on the Render API service, never in source control:

- ENVIRONMENT=production
- SECRET_KEY: unique cryptographically random value, at least 32 bytes
- DATABASE_URL: Supabase PostgreSQL connection string
- CORS_ORIGINS=https://careerpath-ai-frontend-qc26.onrender.com

Never expose the DATABASE_URL or SECRET_KEY in logs, screenshots, GitHub, or frontend configuration.

This is an application hardening pass, not a formal penetration test or security certification.
