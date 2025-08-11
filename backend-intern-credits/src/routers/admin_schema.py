# src/routers/admin_schema.py
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import text
from .. import auth, database




router = APIRouter(prefix="/api/schema", tags=["schema"])

class SqlIn(BaseModel):
    sql: str



@router.post("/apply")
def apply_sql(payload: SqlIn, current_user = Depends(auth.get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="admin required")
    # WARNING: This runs raw SQL. Use with care.
    with database.engine.begin() as conn:
        conn.exec_driver_sql(payload.sql)
    return {"status":"applied"}



