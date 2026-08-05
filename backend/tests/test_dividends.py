from fastapi.testclient import TestClient

from app.auth import users_db
from app.main import app
from app.routes import dividends_db

client = TestClient(app)


def test_create_dividend_and_list_it():
    users_db.clear()
    dividends_db.clear()

    register_response = client.post(
        '/auth/register',
        json={'name': 'Ana', 'email': 'ana@example.com', 'password': 'secret123'},
    )
    assert register_response.status_code == 200
    token = register_response.json()['access_token']

    create_response = client.post(
        '/dividends',
        headers={'Authorization': f'Bearer {token}'},
        json={'asset': 'VTI', 'date': '2026-08-04', 'amount': 145.8, 'source': 'ETF'},
    )
    assert create_response.status_code == 200
    assert create_response.json()['asset'] == 'VTI'

    list_response = client.get('/dividends', headers={'Authorization': f'Bearer {token}'})
    assert list_response.status_code == 200
    payload = list_response.json()
    assert any(item['asset'] == 'VTI' and item['amount'] == 145.8 for item in payload)
