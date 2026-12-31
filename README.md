Python Kubernetes Project.
A Flask web app that stores tasks in Redis, built to practise containers and Kubernetes.
Configuration
Variable	Default	Purpose
REDIS_HOST	localhost	Redis hostname
REDIS_PORT_NUMBER	6379	Redis port
REDIS_PASSWORD	(none)	Redis password
APP_TITLE	Task Tracker	Page heading
Run locally
Needs Python 3.12 and a Redis server on localhost.
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python app.py

Open http://localhost:5000
Production start command
    gunicorn --bind 0.0.0.0:5000 --workers 2 app:app

Endpoints
`/healthz`: liveness probe
`/readyz`: readiness probe (checks Redis)
