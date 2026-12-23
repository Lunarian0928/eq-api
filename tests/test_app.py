import pytest
from fastapi.testclient import TestClient

import app as appmod


class FakeRedis:
    def __init__(self):
        self.d = {}

    def get(self, k):
        return self.d.get(k)

    def set(self, k, v, ex=None):
        self.d[k] = v

    def ping(self):
        return True


class FakeCur:
    def fetchall(self):
        return [(1, 'HPLC', 'available'), (2, 'GC-MS', 'in_use')]


class FakeConn:
    def __enter__(self):
        return self

    def __exit__(self, *a):
        pass

    def execute(self, q):
        return FakeCur()


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(appmod, 'r', FakeRedis())
    monkeypatch.setattr(appmod.psycopg, 'connect', lambda *a, **k: FakeConn())
    return TestClient(appmod.app)


def test_health(client):
    assert client.get('/healthz').json()['status'] == 'ok'


def test_equipment_from_db(client):
    body = client.get('/equipment').json()
    assert body['source'] == 'db' and len(body['items']) == 2


def test_equipment_cached(client):
    client.get('/equipment')
    assert client.get('/equipment').json()['source'] == 'cache'


def test_metrics_exposed(client):
    client.get('/healthz')
    body = client.get('/metrics').text
    assert 'http_requests_total' in body and 'http_request_duration_seconds_bucket' in body
