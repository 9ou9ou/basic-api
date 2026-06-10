# Basic API

A minimal Python API running with Flask, Gunicorn, Docker, and Docker Compose.

## Run

```bash
docker compose up --build
```

Open:

- API: http://localhost:8000/
- Health check: http://localhost:8000/health

Stop the application:

```bash
docker compose down
```
