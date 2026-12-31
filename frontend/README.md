# CareerPath AI frontend

Responsive React + TypeScript + Vite application for the CareerPath AI API.

## Features

- Registration and login with bearer-token authentication
- Career overview dashboard and recommendation cards
- Add/remove personal skills
- Career catalogue and skill-gap view
- PDF resume upload and detected-skill review
- Responsive dark navy and green interface

## Run locally

Start the FastAPI backend first (default: http://127.0.0.1:8000), then run npm install and npm run dev.

Open the local URL printed by Vite. To use a different backend URL, create a local .env file with VITE_API_URL=http://127.0.0.1:8000.

Build for production with npm run build. Check installed packages with npm audit --audit-level=high.

## Authentication storage

The frontend stores bearer tokens in browser sessionStorage, which is cleared when the browser tab/session ends. This is safer than persistent localStorage for reducing token persistence, but it is still accessible to JavaScript executing in the page. A future production upgrade should migrate to Secure, HttpOnly cookies with CSRF protection.

## Deployment

The frontend is deployed as a Render Static Site. Set VITE_API_URL to the deployed FastAPI base URL at build time. Keep CORS on the API restricted to the exact frontend HTTPS origin.