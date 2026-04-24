from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas, crud
from app.database import get_db
from app.utils.security import verify_password, create_token
from app.config import settings

router = APIRouter(prefix='/auth', tags=['auth'])


@router.post('/signup', response_model=schemas.Token)
def signup(payload: schemas.UserCreate, company: schemas.CompanyCreate, db: Session = Depends(get_db)):
    company_obj = db.query(models.Company).filter(models.Company.name == company.name).first()
    if not company_obj:
        company_obj = models.Company(name=company.name)
        db.add(company_obj)
        db.commit()
        db.refresh(company_obj)

    existing = crud.get_user_by_email(db, company_obj.id, payload.email)
    if existing:
        raise HTTPException(status_code=400, detail='User already exists')

    user = crud.create_user(db, company_obj.id, payload)
    role_name = db.query(models.Role).filter(models.Role.id == user.role_id).first().name
    token_data = {'sub': user.id, 'tenant_id': company_obj.id, 'role': role_name}

    return schemas.Token(
        access_token=create_token(token_data, settings.access_token_expire_minutes, 'access'),
        refresh_token=create_token(token_data, settings.refresh_token_expire_minutes, 'refresh'),
    )


@router.post('/login', response_model=schemas.Token)
def login(payload: schemas.LoginRequest, db: Session = Depends(get_db)):
    company = db.query(models.Company).filter(models.Company.name == payload.company_name).first()
    if not company:
        raise HTTPException(status_code=404, detail='Company not found')

    user = crud.get_user_by_email(db, company.id, payload.email)
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail='Invalid credentials')

    token_data = {'sub': user.id, 'tenant_id': company.id, 'role': user.role.name}
    return schemas.Token(
        access_token=create_token(token_data, settings.access_token_expire_minutes, 'access'),
        refresh_token=create_token(token_data, settings.refresh_token_expire_minutes, 'refresh'),
    )


@router.post('/refresh', response_model=schemas.Token)
def refresh(payload: schemas.RefreshRequest):
    from jose import jwt

    decoded = jwt.decode(payload.refresh_token, settings.secret_key, algorithms=[settings.algorithm])
    if decoded.get('type') != 'refresh':
        raise HTTPException(status_code=401, detail='Invalid token type')

    token_data = {'sub': decoded['sub'], 'tenant_id': decoded['tenant_id'], 'role': decoded['role']}
    return schemas.Token(
        access_token=create_token(token_data, settings.access_token_expire_minutes, 'access'),
        refresh_token=create_token(token_data, settings.refresh_token_expire_minutes, 'refresh'),
    )
