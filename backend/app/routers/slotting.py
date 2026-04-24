from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models
from app.database import get_db
from app.utils.deps import get_current_user

router = APIRouter(prefix='/slotting', tags=['slotting'])


@router.get('/suggest/{product_id}')
def suggest_slot(product_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    candidate = (
        db.query(models.Location)
        .filter(models.Location.tenant_id == current_user.tenant_id)
        .order_by(models.Location.rotation_score.desc())
        .first()
    )
    if not candidate:
        return {'product_id': product_id, 'suggestion': None}
    return {
        'product_id': product_id,
        'suggestion': {'location_id': candidate.id, 'zone': candidate.zone, 'shelf': candidate.shelf, 'bin': candidate.bin},
    }
