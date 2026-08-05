from app.domain.models import Transaction
from app.infrastructure.database import SessionLocal


def list_transactions():
    if not SessionLocal:
        return []

    session = SessionLocal()
    try:
        return session.query(Transaction).all()
    finally:
        session.close()
