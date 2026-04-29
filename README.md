# Insighta Web Portal

Initial implementation scaffold for a FastAPI + Jinja2 + htmx portal with:

- HTTP-only cookie session auth
- Refresh token flow
- CSRF middleware
- Protected web routes
- Dashboard, profiles, search, and account page templates

## Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
