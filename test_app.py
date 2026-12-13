from app import app, get_greeting


def test_get_greeting_default():
    assert get_greeting() == "Hola Mundo desde DevOps CI/CD!"


def test_get_greeting_custom():
    assert get_greeting("DevOps") == "Hola DevOps desde DevOps CI/CD!"


def test_home_endpoint():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert "Hola Mundo" in data["message"]
