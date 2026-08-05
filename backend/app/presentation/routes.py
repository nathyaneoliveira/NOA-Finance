from fastapi import APIRouter

from app.application.use_cases import list_transactions

router = APIRouter(prefix='/api', tags=['api'])


@router.get('/health')
def health_check():
    return {'status': 'ok'}


@router.get('/transactions')
def get_transactions():
    return list_transactions()
