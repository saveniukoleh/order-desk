from django.test import Client


def test_health_endpoint():
    response = Client().get("/api/v1/health/", HTTP_HOST="localhost")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
