from fastapi.testclient import TestClient

from app.auth import users_db
from app.main import app
from app.routes import goals_db

client = TestClient(app)


def test_create_goal_and_list_it():
    users_db.clear()
    goals_db.clear()

    register_response = client.post(
        '/auth/register',
        json={'name': 'Ana', 'email': 'ana@example.com', 'password': 'secret123'},
    )
    assert register_response.status_code == 200
    token = register_response.json()['access_token']

    create_response = client.post(
        '/goals',
        headers={'Authorization': f'Bearer {token}'},
        json={
            'title': 'Viagem',
            'target_amount': 5000.0,
            'current_amount': 1800.0,
            'deadline': '2026-12-31',
            'category': 'Lazer',
            'notes': 'Objetivo anual',
        },
    )
    assert create_response.status_code == 200
    assert create_response.json()['title'] == 'Viagem'

    list_response = client.get('/goals', headers={'Authorization': f'Bearer {token}'})
    assert list_response.status_code == 200
    payload = list_response.json()
    assert any(item['title'] == 'Viagem' and item['progress_percentage'] == 36.0 for item in payload)
