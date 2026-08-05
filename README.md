# NOA Finance

Aplicação financeira full-stack com frontend React + Vite + TypeScript, backend FastAPI e arquitetura preparada para evolução.

## Estrutura do projeto

- frontend/: interface web
- backend/: API e regras de negócio
- database/: scripts e migrations
- docs/: documentação e referências

## Stack

- React + Vite + TypeScript
- Tailwind CSS
- FastAPI + SQLAlchemy + Alembic
- PostgreSQL
- Docker + Docker Compose
- ESLint + Prettier

## Variáveis de ambiente

Copie os arquivos de exemplo e ajuste os valores:

- backend/.env.example
- frontend/.env.example

## Como executar localmente

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Com Docker

```bash
docker compose up --build
```

## Scripts úteis

- Backend: `uvicorn app.main:app --reload`
- Frontend: `npm run dev`
- Testes: `pytest -q`
- Build: `npm run build`
