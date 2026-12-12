# Todo Observe - Package, Deploy and Observe a Small App

ESOF401 Final Assignment. Student: **Youssef - 20232022140**

A small Flask To-Do API that is packaged with **Docker**, built/tested/packaged by
**GitHub Actions**, and monitored with **Prometheus + Grafana**.

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/health` | Application status |
| GET | `/metrics` | Prometheus metrics |
| GET | `/todos` | List todos |
| POST | `/todos` | Create todo (`{"title": "..."}`) |
| DELETE | `/todos/<id>` | Delete todo |
| GET | `/slow` | Slow request (1.5 s), for latency demos |
| GET | `/error` | Returns HTTP 500, for error demos |

All requests are logged as one JSON object per line (timestamp, level, message,
student, method, path, status, duration_ms).

## Run everything (Docker Compose)

Requirements: Docker Desktop.

```bash
docker compose up --build
```

| Service | URL |
|---|---|
| App | http://localhost:8000/health |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 (admin / admin, local demo only) |

## Generate traffic

Open these in a browser and refresh several times:

- http://localhost:8000/health
- http://localhost:8000/error
- http://localhost:8000/slow

## Grafana setup

1. Open http://localhost:3000 and log in.
2. Connections > Data sources > Add > Prometheus, URL: `http://prometheus:9090`, then Save & test.
3. Dashboards > New > Import, upload `grafana-dashboard.json`
   (select the Prometheus data source if asked).

The dashboard has two panels: requests per second and p95 latency.

## Run locally without Docker

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
python -m app.main             # http://localhost:8000/health
```

## Run the tests

```bash
python -m pytest -v
```

## CI/CD (GitHub Actions)

`.github/workflows/ci.yml` runs on every push to `main`:

1. Checkout
2. Set up Python and install dependencies
3. Run tests (pytest)
4. Build the Docker image
5. Push the image to GitHub Container Registry (ghcr.io)

## Repository files

| File | Purpose |
|---|---|
| `app/` | Flask application and JSON logging |
| `tests/` | Automated tests |
| `Dockerfile` | Container image of the app |
| `docker-compose.yml` | App + Prometheus + Grafana |
| `prometheus.yml` | Scrape config (target `app:8000/metrics`) |
| `grafana-dashboard.json` | Exported Grafana dashboard |
| `.github/workflows/ci.yml` | CI pipeline |

## AI assistance

An AI assistant (Claude) was used to help understand concepts and debug setup
problems. All configuration was run, tested and understood by the student.

## Logging with Loki (bonus tool)

Logs are collected by Grafana Alloy (alloy-config.alloy), stored in Loki and searched in Grafana.

1. Open http://localhost:3000 > Connections > Data sources > Add > Loki.
2. URL: http://loki:3100, then Save and test.
3. Open Explore, choose Loki, and run these queries:

    {container="todo-app"}
    {container="todo-app"} | json | level="ERROR"

The first shows all application logs, the second only the ERROR level.
