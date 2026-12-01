import redis
from flask import Flask, Response

app = Flask(__name__)
cache = redis.Redis(host="redis", port=6379)


@app.route("/")
def hello():
    count = cache.incr("hits")
    return f"Hello World! I have been seen {count} times.\n"


@app.route("/metrics")
def metrics():
    count = int(cache.get("hits") or 0)
    body = (
        "# HELP view_count Flask-Redis-App visit counter\n"
        "# TYPE view_count counter\n"
        f'view_count{{service="Flask-Redis-App"}} {count}\n'
    )
    return Response(body, content_type="text/plain; version=0.0.4; charset=utf-8")
