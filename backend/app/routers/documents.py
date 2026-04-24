from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session
from PIL import Image
import pytesseract
import io

from app import models, schemas
from app.database import get_db
from app.utils.deps import get_current_user

router = APIRouter(prefix='/documents', tags=['documents'])


@router.post('/upload', response_model=schemas.DocumentOut)
async def upload_document(file: UploadFile = File(...), db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    content = await file.read()
    text = None
    try:
        image = Image.open(io.BytesIO(content))
        text = pytesseract.image_to_string(image)
    except Exception:
        text = 'OCR skipped: unsupported document preview in demo.'

    doc = models.Document(tenant_id=current_user.tenant_id, filename=file.filename, parsed_text=text)
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return doc


@router.get('', response_model=list[schemas.DocumentOut])
def list_documents(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.Document).filter(models.Document.tenant_id == current_user.tenant_id).all()
