# Munshi
AI helps teachers check answer sheets. AI suggests, the teacher decides.

PRD: https://claude.ai/artifact/Ejesde7Kqx1KkRYgKdHYU9

## Start
1. `cp .env.example .env` and add your keys.
2. `docker compose up -d` (PostgreSQL + Redis)
3. `cd backend && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`
4. `uvicorn app.main:app --reload`
5. Frontend (run once, from the repo root): `npx create-next-app@latest frontend` (move frontend/README.md out first)

## First task: handwriting test
Put `q1.jpg` and `q1.txt` (exactly what is written) in `samples/`, then run `python eval/handwriting_test.py`.

Only use made-up or public answer sheets.
