# Stockly - Multi-tenant Warehouse Management System

## Tech Stack
- Backend: FastAPI + SQLAlchemy + PostgreSQL
- Frontend: Next.js + Tailwind CSS
- Auth: JWT access + refresh tokens
- Multi-tenancy: `tenant_id` data isolation

## Project Structure
```
/backend
/frontend
/docker-compose.yml
/README.md
```

## Environment Variables
### Backend (`backend/.env`)
- `SECRET_KEY`
- `ALGORITHM`
- `ACCESS_TOKEN_EXPIRE_MINUTES`
- `REFRESH_TOKEN_EXPIRE_MINUTES`
- `DATABASE_URL`
- `FRONTEND_URL`

### Frontend
- `NEXT_PUBLIC_API_URL`

## Run with Docker
```bash
docker compose up --build
```
- Backend: http://localhost:8000
- OpenAPI docs: http://localhost:8000/docs
- Frontend: http://localhost:3000

## Local Development
### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
./start.sh
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Migrations
```bash
cd backend
alembic -c alembic.ini revision --autogenerate -m "message"
alembic -c alembic.ini upgrade head
```

## Adding New Features
1. Create SQLAlchemy model in `backend/app/models.py`
2. Add Pydantic schema in `backend/app/schemas.py`
3. Implement logic in `backend/app/crud.py` or router file
4. Add API route under `backend/app/routers/`
5. Build matching UI page/component in `frontend/app/` or `frontend/components/`
6. Create migration and apply with Alembic
