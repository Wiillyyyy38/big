from datetime import timedelta

import numpy as np
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sklearn.linear_model import LinearRegression

from app import models
from app.database import get_db
from app.utils.deps import get_current_user

router = APIRouter(prefix='/forecast', tags=['forecast'])


@router.get('/{product_id}')
def forecast(product_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    rows = (
        db.query(models.ForecastData)
        .filter(models.ForecastData.tenant_id == current_user.tenant_id, models.ForecastData.product_id == product_id)
        .order_by(models.ForecastData.ds.asc())
        .all()
    )
    if len(rows) < 3:
        return {'product_id': product_id, 'forecast': [], 'note': 'Not enough data'}

    X = np.array([[i] for i in range(len(rows))])
    y = np.array([r.y for r in rows])
    model = LinearRegression().fit(X, y)
    future_idx = np.array([[len(rows) + i] for i in range(7)])
    pred = model.predict(future_idx)

    last_date = rows[-1].ds
    return {
        'product_id': product_id,
        'forecast': [
            {'date': (last_date + timedelta(days=i + 1)).date().isoformat(), 'demand': float(max(0, p))}
            for i, p in enumerate(pred)
        ],
    }
