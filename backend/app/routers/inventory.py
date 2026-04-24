from io import BytesIO

import pandas as pd
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.utils.deps import get_current_user

router = APIRouter(prefix='/inventory', tags=['inventory'])


@router.get('', response_model=list[schemas.InventoryOut])
def list_inventory(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    rows = (
        db.query(models.Inventory, models.Product)
        .join(models.Product, models.Inventory.product_id == models.Product.id)
        .filter(models.Inventory.tenant_id == current_user.tenant_id)
        .all()
    )
    return [
        schemas.InventoryOut(
            id=inv.id,
            tenant_id=inv.tenant_id,
            product_id=inv.product_id,
            location_id=inv.location_id,
            quantity=inv.quantity,
            min_stock_alert=inv.quantity < product.min_stock,
        )
        for inv, product in rows
    ]


@router.put('/{inventory_id}', response_model=schemas.InventoryOut)
def update_inventory(inventory_id: int, payload: schemas.InventoryUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    inv = db.query(models.Inventory).filter(models.Inventory.id == inventory_id, models.Inventory.tenant_id == current_user.tenant_id).first()
    if not inv:
        raise HTTPException(status_code=404, detail='Inventory row not found')
    inv.quantity = payload.quantity
    db.commit()
    db.refresh(inv)
    product = db.query(models.Product).filter(models.Product.id == inv.product_id).first()
    return schemas.InventoryOut(
        id=inv.id,
        tenant_id=inv.tenant_id,
        product_id=inv.product_id,
        location_id=inv.location_id,
        quantity=inv.quantity,
        min_stock_alert=inv.quantity < product.min_stock,
    )


@router.post('/export')
def export_inventory(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    rows = db.query(models.Inventory).filter(models.Inventory.tenant_id == current_user.tenant_id).all()
    df = pd.DataFrame([
        {'id': r.id, 'product_id': r.product_id, 'location_id': r.location_id, 'quantity': r.quantity}
        for r in rows
    ])
    output = BytesIO()
    df.to_excel(output, index=False)
    output.seek(0)
    return StreamingResponse(output, media_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', headers={'Content-Disposition': 'attachment; filename=inventory.xlsx'})
