from fastapi.testclient import TestClient

from app.api.main import app
client = TestClient(app)


def test_chat_validation():

    response = client.post(
        "/api/v1/chat",
        json={
            "message": "",
            "output_language": "English",
            "thread_id": "test-thread",
        },
    )

    assert response.status_code == 422


def test_chat_missing_thread():

    response = client.post(
        "/api/v1/chat",
        json={
            "message": "Hello",
            "output_language": "English",
        },
    )

    assert response.status_code == 422