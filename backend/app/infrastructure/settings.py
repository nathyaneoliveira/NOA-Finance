import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    database_url: str = os.getenv('DATABASE_URL', 'postgresql+psycopg2://noa:noa123@localhost:5432/noa_finance')
    secret_key: str = os.getenv('SECRET_KEY', 'dev-secret')
    algorithm: str = os.getenv('ALGORITHM', 'HS256')
    access_token_expire_minutes: int = int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES', '30'))
    cors_origins: str = os.getenv('CORS_ORIGINS', 'http://localhost:5173')


settings = Settings()
