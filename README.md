# backend-automation-playground

## Day 2 Scope
- FastAPI app with production-style folder structure
- PostgreSQL integration via SQLAlchemy 2.0
- Task create/list endpoints

## Run locally
1. Start Postgres:
   ```bash
   docker compose up -d db
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run API:
   ```bash
   uvicorn app.main:app --reload
   ```

## Endpoints
- `GET /health`
- `POST /tasks`
- `GET /tasks`
