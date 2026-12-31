import os
import socket

from flask import Flask, redirect, render_template, request, url_for
from redis import Redis, RedisError

app = Flask(__name__)

db = Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT_NUMBER", "6379")),
    password=os.getenv("REDIS_PASSWORD") or None,
    decode_responses=True,
    socket_connect_timeout=2,
    socket_timeout=2,
)
APP_TITLE = os.getenv("APP_TITLE", "Abhilash Store")
PRODUCTS = {"WiredHeadphones 🎧": 2499, "Smart watch ⌚": 3999, "Sneakers 👟": 1899, "Backpack 🎒": 1499}


@app.get("/")
def index():
    tasks = sorted(db.hgetall("tasks").items(), key=lambda t: int(t[0]))
    total = sum(PRODUCTS.get(name, 0) for _, name in tasks)
    return render_template("index.html", title=APP_TITLE, tasks=tasks, total=total,
                           products=PRODUCTS, pod=socket.gethostname())


@app.post("/add")
def add():
    text = request.form.get("text", "")
    if text in PRODUCTS:
        db.hset("tasks", db.incr("task_id"), text)
    return redirect(url_for("index"))


@app.post("/delete/<int:task_id>")
def delete(task_id):
    db.hdel("tasks", task_id)
    return redirect(url_for("index"))


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/readyz")
def readyz():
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
