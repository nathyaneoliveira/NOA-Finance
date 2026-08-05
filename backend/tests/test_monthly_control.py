from fastapi.testclient import TestClient

from app.auth import create_access_token, users_db
from app.main import app

client = TestClient(app)


def test_monthly_control_endpoint_returns_monthly_summary():
    users_db['monthly@example.com'] = {
        'name': 'Monthly User',
        'email': 'monthly@example.com',
        'password': 'hashed-password',
    }
    token = create_access_token('monthly@example.com')

    response = client.get('/monthly-control', headers={'Authorization': f'Bearer {token}'})

    assert response.status_code == 200
    payload = response.json()
    assert payload['months']
    assert payload['selected_month']
    assert payload['summary']['total_month'] >= 0
