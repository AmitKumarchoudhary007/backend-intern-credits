# src/scheduler.py
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime
from .database import SessionLocal
from . import models
from pytz import utc




def add_daily_credits_job():
    db = SessionLocal()
    try:
        users = db.query(models.User).all()
        for u in users:
            c = db.query(models.Credit).filter(models.Credit.user_id == u.user_id).first()
            if not c:
                c = models.Credit(user_id=u.user_id, credits=5, last_updated=datetime.utcnow())
                db.add(c)
            else:
                c.credits += 5
                c.last_updated = datetime.utcnow()
        db.commit()
    finally:
        db.close()


        

def start_scheduler():
    scheduler = AsyncIOScheduler(timezone=utc)
    # every day at 00:00 UTC
    trigger = CronTrigger(hour=0, minute=0, timezone=utc)
    scheduler.add_job(add_daily_credits_job, trigger)
    scheduler.start()
    return scheduler
