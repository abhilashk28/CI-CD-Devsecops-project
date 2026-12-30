import os
import socket

from flask import Flask, redirect, render_template, request, url_for
from redis import Redis, RedisError

app = Flask(__name__)

# Configuration comes from environment variables (ConfigMap / Secret in Kubernetes).
# REDIS_PORT_NUMBER avoids a clash: Kubernetes sets REDIS_PORT=tcp://... automatically
# when a Service is named "redis".
db = Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT_NUMBER", "6379")),
    password=os.getenv("REDIS_PASSWORD") or None,
    decode_responses=True,
    socket_connect_timeout=2,
    socket_timeout=2,
)
APP_TITLE = os.getenv("APP_TITLE", "Task Tracker")


@app.get("/")
def index():
    tasks = db.hgetall("tasks")
    ordered = sorted(tasks.items(), key=lambda item: int(item[0]))
    return render_template(
        "index.html", title=APP_TITLE, tasks=ordered, pod=socket.gethostname()
    )


@app.post("/add")
def add():
    text = request.form.get("text", "").strip()[:200]
    if text:
        db.hset("tasks", db.incr("task_id"), text)
    return redirect(url_for("index"))


@app.post("/delete/<int:task_id>")
def delete(task_id):
    db.hdel("tasks", task_id)
    return redirect(url_for("index"))


@app.get("/healthz")
def healthz():
    """Liveness probe: is the web process running?"""
    return {"status": "ok"}


@app.get("/readyz")
def readyz():
    """Readiness probe: can this pod reach Redis?"""
    try:
        db.ping()
    except RedisError:
        return {"status": "redis unavailable"}, 503
    return {"status": "ready"}


@app.errorhandler(RedisError)
def redis_down(_error):
    return "The database is unreachable. Check that Redis is running.", 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

