from fastapi.testclient import TestClient

from app.auth import users_db
from app.main import app

client = TestClient(app)


def test_register_and_login_flow():
    users_db.clear()

    register_response = client.post(
        '/auth/register',
        json={'name': 'Ana', 'email': 'ana@example.com', 'password': 'secret123'},
    )
    assert register_response.status_code == 200
    assert register_response.json()['user']['email'] == 'ana@example.com'

    login_response = client.post(
        '/auth/login',
        json={'email': 'ana@example.com', 'password': 'secret123'},
    )
    assert login_response.status_code == 200
    assert 'access_token' in login_response.json()

    token = login_response.json()['access_token']
    dashboard_response = client.get('/dashboard', headers={'Authorization': f'Bearer {token}'})
    assert dashboard_response.status_code == 200
