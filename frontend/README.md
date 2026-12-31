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
Start the FastAPI backend first (default: http://127.0.0.1:8000), then:

```bash
npm install
npm run dev
```

Open the local URL printed by Vite. To use a different backend URL, create a `.env` file:

```env
VITE_API_URL=http://127.0.0.1:8000
```

Build for production with `npm run build`.

The frontend expects the API endpoints documented in the repository root README. Authentication is stored in browser localStorage in this starter; production deployments should review token storage and add stronger security controls.
