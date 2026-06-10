# Basic API

A minimal Python API running with Flask, Gunicorn, Docker, and Docker Compose.

## Run

Create your local environment file:

```bash
cp .env.Example .env
```

Edit `.env` as needed, then start the application:

```bash
docker compose up --build
```

Override the default application message:

```bash
APP_MESSAGE="Hello from my environment" docker compose up --build
```

Open:

- API: http://localhost:8000/
- Health check: http://localhost:8000/health

Stop the application:

```bash
docker compose down
```
