from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models
from app.database import get_db
from app.utils.deps import get_current_user

router = APIRouter(prefix='/search', tags=['search'])


@router.get('')
def semantic_search(q: str, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    products = db.query(models.Product).filter(models.Product.tenant_id == current_user.tenant_id).all()
    docs = db.query(models.Document).filter(models.Document.tenant_id == current_user.tenant_id).all()

    ql = q.lower()
    product_hits = [p.name for p in products if ql in p.name.lower() or ql in (p.description or '').lower()]
    doc_hits = [d.filename for d in docs if ql in (d.parsed_text or '').lower() or ql in d.filename.lower()]

    return {'query': q, 'products': product_hits, 'documents': doc_hits}
