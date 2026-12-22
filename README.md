# eq-api

DevOps 실습 과정에서 만드는 장비 조회 API입니다(FastAPI + PostgreSQL + Redis).

## 실행

    cp .env.example .env    # DB_PASSWORD 값을 채웁니다
    docker compose up -d --wait
    curl localhost:8000/equipment

## 테스트

    python3 -m venv .venv && . .venv/bin/activate
    pip install -r requirements.txt -r requirements-dev.txt
    ruff check . && pytest -q

![CI](https://github.com/Lunarian0928/eq-api/actions/workflows/ci.yml/badge.svg)
# direct
