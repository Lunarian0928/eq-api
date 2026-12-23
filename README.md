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

## 작업 흐름

main 은 보호되어 있어 직접 push 할 수 없습니다. `feature/이름` 브랜치에서 작업하고 PR을 열면 CI의 test 잡이 자동으로 돌고, 통과해야 squash merge 할 수 있습니다. main 에 병합되면 build-push 잡이 이미지를 빌드해 Trivy로 검사한 뒤 GHCR에 커밋 SHA 태그와 latest 태그로 올립니다. 이어서 인프라 저장소(eq-api-infra)에 이미지 태그를 그 커밋 SHA 로 바꾸는 배포 PR(`deploy/<sha>`)을 엽니다. 그 PR 이 병합되면 Argo CD 가 클러스터에 반영합니다.

![CI](https://github.com/Lunarian0928/eq-api/actions/workflows/ci.yml/badge.svg)
