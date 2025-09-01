from sqlalchemy.orm import Session
from app import models, schemas

def save_channels(db: Session, channels: list[dict]):
    for ch in channels:
        if not db.query(models.Channel).filter(models.Channel.id == ch["id"]).first():
            db_channel = models.Channel(id=ch["id"], name=ch["name"])
            db.add(db_channel)
    db.commit()

def get_channels(db: Session):
    return db.query(models.Channel).all()
