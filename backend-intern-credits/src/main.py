# src/main.py
from fastapi import FastAPI
from .database import engine, Base
from .routers import credits, admin_schema
from .scheduler import start_scheduler



app = FastAPI(title="LawVriksh Credits Service")



@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
    start_scheduler()


    

app.include_router(credits.router)
app.include_router(admin_schema.router)
