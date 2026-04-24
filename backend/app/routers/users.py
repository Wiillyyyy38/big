from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.database import get_db
from app.utils.deps import get_current_user, require_role

router = APIRouter(prefix='/users', tags=['users'])


@router.get('', response_model=list[schemas.UserOut])
def get_users(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    return crud.list_users(db, current_user.tenant_id)


@router.post('', response_model=schemas.UserOut, dependencies=[Depends(require_role('Admin'))])
def create_user(payload: schemas.UserCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    if crud.get_user_by_email(db, current_user.tenant_id, payload.email):
        raise HTTPException(status_code=400, detail='Email already exists')
    return crud.create_user(db, current_user.tenant_id, payload)


@router.put('/{user_id}', response_model=schemas.UserOut, dependencies=[Depends(require_role('Admin'))])
def update_user(user_id: int, payload: schemas.UserUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    user = db.query(models.User).filter(models.User.id == user_id, models.User.tenant_id == current_user.tenant_id).first()
    if not user:
        raise HTTPException(status_code=404, detail='User not found')

    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user


@router.delete('/{user_id}', dependencies=[Depends(require_role('Admin'))])
def delete_user(user_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    user = db.query(models.User).filter(models.User.id == user_id, models.User.tenant_id == current_user.tenant_id).first()
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    db.delete(user)
    db.commit()
    return {'ok': True}
