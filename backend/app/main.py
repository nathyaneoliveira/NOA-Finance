from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.auth import LoginRequest, RegisterRequest, TokenResponse, authenticate_user, create_access_token, get_current_user, hash_password, users_db
from app.infrastructure.settings import settings
from app.presentation.routes import router as presentation_router
from app.routes import router

app = FastAPI(title='NOA Finance API', version='0.1.0')

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins.split(',') if settings.cors_origins else ['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(router)
app.include_router(presentation_router)


@app.post('/auth/register', response_model=TokenResponse)
def register(payload: RegisterRequest):
    if payload.email in users_db:
        raise ValueError('User already exists')

    user = {
        'name': payload.name,
        'email': payload.email,
        'password': hash_password(payload.password),
    }
    users_db[payload.email] = user
    token = create_access_token(payload.email)
    return TokenResponse(access_token=token, user={'name': user['name'], 'email': user['email']})


@app.post('/auth/login', response_model=TokenResponse)
def login(payload: LoginRequest):
    user = authenticate_user(payload.email, payload.password)
    if not user:
        raise ValueError('Invalid credentials')

    token = create_access_token(payload.email)
    return TokenResponse(access_token=token, user={'name': user['name'], 'email': user['email']})


@app.get('/health')
def health_check():
    return {'status': 'ok'}
