from fastapi.testclient import TestClient

from app.auth import users_db
from app.main import app

client = TestClient(app)


def test_reports_endpoint_returns_summary():
    users_db.clear()

    register_response = client.post(
        '/auth/register',
        json={'name': 'Ana', 'email': 'ana@example.com', 'password': 'secret123'},
    )
    assert register_response.status_code == 200
    token = register_response.json()['access_token']

    response = client.get('/reports', headers={'Authorization': f'Bearer {token}'})
    assert response.status_code == 200
    payload = response.json()
    assert payload['monthly_income'] > 0
    assert payload['monthly_expenses'] > 0
    assert payload['net_balance'] != 0
