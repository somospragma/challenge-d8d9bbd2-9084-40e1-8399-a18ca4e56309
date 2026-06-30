from fastapi.testclient import TestClient
from src.main.python.observability_service import app

client = TestClient(app)

def test_monitor():
    response = client.post('/monitor', json={'metric1': 0.9, 'metric2': 0.8})
    assert response.status_code == 200
    assert response.json() == {'analysis': 'OK'}