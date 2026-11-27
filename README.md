# FastAPI User API with Redis Caching

A user-management REST API built with FastAPI and SQLAlchemy that caches the user list in **Redis** to speed up repeated reads. Built as Task 4 of my backend development internship at Prodigy InfoTech.

## Features
- Create, read, update and delete users (`/users`)
- `GET /users` returns data from **Redis** when it's cached, or from the database otherwise, along with the source and response time so you can see the speed-up
- Cache entries expire after 60 seconds
- The cache is cleared automatically whenever a user is created, updated or deleted, so data never goes stale
- Falls back to the database alone if Redis isn't running
- Interactive API docs at `/docs` (Swagger UI)

## Tech stack
Python · FastAPI · SQLAlchemy · Pydantic · Redis · SQLite · Uvicorn

## Project structure
```
app/
├── main.py          # FastAPI app and router registration
├── database.py      # SQLAlchemy engine and session
├── models.py        # User table
├── schemas.py       # Pydantic request/response models
├── crud.py          # Database operations
├── cache.py         # Redis get / set / delete helpers
└── routers/
    └── users.py     # /users endpoints with caching
```

## Run locally
```bash
pip install -r requirements.txt
# start Redis (optional, the app still works without it)
redis-server
uvicorn app.main:app --reload
```
Then open http://127.0.0.1:8000/docs

## Example response
```json
{ "source": "cache", "time": 0.0004, "data": [{ "id": 1, "name": "Surya", "email": "surya@example.com" }] }
```
