# src/routers/credits.py
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session
from datetime import datetime
from .. import models, auth



router = APIRouter(prefix="/api/credits", tags=["credits"])

class AmountIn(BaseModel):
    amount: int




@router.get("/{user_id}")
def get_credits(user_id: int, db: Session = Depends(auth.get_db)):
    credit = db.query(models.Credit).filter(models.Credit.user_id == user_id).first()
    if not credit:
        raise HTTPException(status_code=404, detail="User credits not found")
    return {"user_id": user_id, "credits": credit.credits, "last_updated": credit.last_updated.isoformat()}




@router.post("/{user_id}/add")
def add_credits(user_id: int, payload: AmountIn, db: Session = Depends(auth.get_db), current_user = Depends(auth.get_current_user)):
    # allow users to add to their own account or admin
    if current_user.user_id != user_id and not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not allowed")
    credit = db.query(models.Credit).filter(models.Credit.user_id == user_id).first()
    if not credit:
        # create
        from datetime import datetime
        new = models.Credit(user_id=user_id, credits=payload.amount, last_updated=datetime.utcnow())
        db.add(new)
    else:
        credit.credits += payload.amount
        credit.last_updated = datetime.utcnow()
    db.commit()
    return {"status":"ok"}




@router.post("/{user_id}/deduct")
def deduct_credits(user_id: int, payload: AmountIn, db: Session = Depends(auth.get_db), current_user = Depends(auth.get_current_user)):
    if current_user.user_id != user_id and not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not allowed")
    credit = db.query(models.Credit).filter(models.Credit.user_id == user_id).first()
    if not credit or credit.credits < payload.amount:
        raise HTTPException(status_code=400, detail="Insufficient credits")
    credit.credits -= payload.amount
    credit.last_updated = datetime.utcnow()
    db.commit()
    return {"status":"ok"}





@router.patch("/{user_id}/reset")
def reset_credits(user_id: int, db: Session = Depends(auth.get_db), current_user = Depends(auth.get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Admin only")
    credit = db.query(models.Credit).filter(models.Credit.user_id == user_id).first()
    if not credit:
        credit = models.Credit(user_id=user_id, credits=0, last_updated=datetime.utcnow())
        db.add(credit)
    else:
        credit.credits = 0
        credit.last_updated = datetime.utcnow()
    db.commit()
    return {"status":"ok"}




