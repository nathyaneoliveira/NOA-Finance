from fastapi.testclient import TestClient

from app.auth import create_access_token, users_db
from app.main import app

client = TestClient(app)


def test_dashboard_returns_alerts_and_upcoming_items():
    users_db['dashboard@example.com'] = {
        'name': 'Dashboard User',
        'email': 'dashboard@example.com',
        'password': 'hashed-password',
    }
    token = create_access_token('dashboard@example.com')

    response = client.get('/dashboard', headers={'Authorization': f'Bearer {token}'})

    assert response.status_code == 200
    payload = response.json()
    assert 'alerts' in payload
    assert 'upcoming_installments' in payload
    assert 'chart_data' in payload
