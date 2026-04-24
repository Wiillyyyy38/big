from sqlalchemy.orm import Session

from app import models, schemas
from app.utils.security import get_password_hash


def get_user_by_email(db: Session, tenant_id: int, email: str):
    return db.query(models.User).filter(models.User.tenant_id == tenant_id, models.User.email == email).first()


def create_user(db: Session, tenant_id: int, user: schemas.UserCreate):
    db_user = models.User(
        tenant_id=tenant_id,
        role_id=user.role_id,
        email=user.email,
        full_name=user.full_name,
        hashed_password=get_password_hash(user.password),
        is_active=user.is_active,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def list_users(db: Session, tenant_id: int):
    return db.query(models.User).filter(models.User.tenant_id == tenant_id).all()
