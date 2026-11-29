# JARVIS - AI Job Application & Referral Automation Platform

An end-to-end AI-powered automated job application platform that autonomously discovers jobs, generates tailored resumes, applies to positions, manages referrals, and handles email communications.

[![CI](https://github.com/tramakrishna3012/JARVIS/actions/workflows/ci.yml/badge.svg)](https://github.com/tramakrishna3012/JARVIS/actions/workflows/ci.yml)

**Live demo:** [jarvis-nine-rose.vercel.app](https://jarvis-nine-rose.vercel.app) (frontend on Vercel) · API docs: [jarvis-b30w.onrender.com/docs](https://jarvis-b30w.onrender.com/docs) (free Render instance; the first request after idle can take ~50 s)

## 🏗️ Architecture

A Next.js frontend talks to a FastAPI REST API over JWT-authenticated HTTPS; the API stores users, jobs, resumes and applications in PostgreSQL and calls Google Gemini to tailor resumes and draft emails.

- **Frontend**: Next.js 15 + React 19 (TypeScript), TanStack Query, Tailwind — deployed on Vercel
- **Backend**: FastAPI (Python 3.12), SQLAlchemy 2 (async) + asyncpg — Docker image deployed on Render
- **Database**: PostgreSQL
- **Cache**: Redis (optional)
- **AI/LLM**: Google Gemini (`google-generativeai`)
- **Auth**: JWT access/refresh tokens (PyJWT), bcrypt password hashing

### Highlights

- 50+ REST endpoints across auth, profiles, jobs, resumes, applications, referrals and email
- Resume parsing (pypdf) and generation (ReportLab, python-docx)
- CI on every push: backend pytest + frontend production build

## 📁 Project Structure

```
JARVIS/
├── backend/              # Python FastAPI backend
│   ├── app/
│   │   ├── api/         # API routes
│   │   ├── core/        # Config, security
│   │   ├── models/      # SQLAlchemy models
│   │   ├── schemas/     # Pydantic schemas
│   │   ├── services/    # Business logic
│   │   └── agents/      # AI orchestration
│   └── requirements.txt
├── frontend/            # Next.js frontend
│   ├── src/
│   │   ├── app/        # App router pages
│   │   ├── components/ # React components
│   │   └── lib/        # Utilities
│   └── package.json
└── vercel.json
```

## 🚀 Quick Start

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
PYTHONPATH=src uvicorn app.server:app --reload   # PowerShell: $env:PYTHONPATH='src'; uvicorn app.server:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## 🔧 Environment Variables

Create `.env` files in both `backend/` and `frontend/`:

### Backend (.env)
```
DATABASE_URL=postgresql://...
REDIS_URL=redis://...
GEMINI_API_KEY=your-gemini-api-key
JWT_SECRET=generate-32+-random-chars   # e.g. openssl rand -hex 32
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email
SMTP_PASSWORD=your-password
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 📚 API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🔐 Security

- JWT authentication with refresh tokens
- OAuth 2.0 for LinkedIn integration
- bcrypt password hashing
- Rate limiting on all endpoints
- Full audit logging

## 📄 License

MIT
