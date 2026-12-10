# Todo Observe – Deploy and Observe a Small Application

Final assignment for ESOF401 (Software Deployment and Maintenance).
Author: **Your Name – Student ID**

A tiny Flask To-Do API that is packaged, deployed and observed with free tools.

## Endpoints
| Method | Path | Description |
|---|---|---|
| GET | `/health` | Application status |
| GET | `/todos` | List todos |
| POST | `/todos` | Create todo (`{"title": "..."}`) |
| DELETE | `/todos/<id>` | Delete todo |
| GET | `/slow` | Slow request (1.5 s) – for latency/tracing demos |
| GET | `/error` | Returns HTTP 500 – for error log/alert demos |

All requests are logged as one JSON object per line (timestamp, level, message, method, path, status, duration).

## Run locally
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m app.main            # http://localhost:8000/health
```

## Run the tests
```bash
pytest -v
```

## Roadmap (added in the next steps)
- Docker + docker-compose
- GitHub Actions pipeline (build → test → package)
- Prometheus + Grafana monitoring
- Optional 4th tool (Loki or Jaeger)
