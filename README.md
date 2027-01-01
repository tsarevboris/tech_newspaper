# Tech Newspaper

A personal tech newspaper for finding relevant articles from newsletters and feeds and saving them for later.

## Local development

| Task | Command |
| --- | --- |
| Run FastAPI at <http://127.0.0.1:8000/> | `uv run fastapi dev main.py` |
| Run tests | `uv run pytest -q` |

**Optional PostgreSQL:** The app and tests run without it. For Docker Compose, set `POSTGRES_PASSWORD` in the Git-ignored `.env` file at the project root.

| Task | Command |
| --- | --- |
| Start PostgreSQL | `docker compose up -d db` |
| Open psql | `docker compose exec db psql -U postgres -d tech_newspaper` |

[Learning notes and documentation links](LEARNING.md)
