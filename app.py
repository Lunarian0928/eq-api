import json
import os

import psycopg
import redis
from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="Equipment API")

DB_URL = os.getenv("DB_URL", "postgresql://postgres:devpass@db:5432/eq")
r = redis.Redis(host=os.getenv("REDIS_HOST", "cache"), port=6379, decode_responses=True)


@app.get("/healthz")
def health():
    with psycopg.connect(DB_URL, connect_timeout=2) as c:
        c.execute("SELECT 1")
    r.ping()
    return {"status": "ok", "env": os.getenv("APP_ENV", "dev")}


@app.get("/equipment")
def list_equipment(status: str | None = None):
    if (hit := r.get("equipment")):
        return {"source": "cache", "items": json.loads(hit)}
    with psycopg.connect(DB_URL) as c:
        rows = c.execute("SELECT id, name, status FROM equipment ORDER BY id").fetchall()
    items = [{"id": i, "name": n, "status": s} for i, n, s in rows]
    r.set("equipment", json.dumps(items), ex=30)  # 30초 캐시
    return {"source": "db", "items": items}


Instrumentator().instrument(app).expose(app)  # GET /metrics (Prometheus 가 긁어 가는 주소)
