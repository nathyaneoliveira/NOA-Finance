from fastapi.testclient import TestClient

from app.auth import create_access_token, users_db
from app.main import app

client = TestClient(app)


def test_purchase_overview_returns_summary_and_future_installments():
    users_db['purchases@example.com'] = {
        'name': 'Purchase User',
        'email': 'purchases@example.com',
        'password': 'hashed-password',
    }
    token = create_access_token('purchases@example.com')

    response = client.post(
        '/purchases',
        headers={'Authorization': f'Bearer {token}'},
        json={
            'title': 'Notebook',
            'category': 'Tecnologia',
            'store': 'Kabum',
            'amount': 1200,
            'installments': 3,
            'purchase_date': '2026-08-01',
            'first_installment_date': '2026-08-10',
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert len(payload['installments_list']) == 3

    overview = client.get('/purchases/overview', headers={'Authorization': f'Bearer {token}'}).json()
    assert overview['remaining_amount'] >= 0
    assert overview['purchase_history']
    assert overview['future_installments']
