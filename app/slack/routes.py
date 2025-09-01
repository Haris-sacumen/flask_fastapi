from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Channel,Users
from app.slack.slack_client import Client

router = APIRouter()

def save_channels(db: Session, channels: list):
    for ch in channels:
        # Avoid duplicates
        db_channel = db.query(Channel).filter(Channel.id == ch["id"]).first()
        if not db_channel:
            new_ch = Channel(id=ch["id"], name=ch["name"], slack_id=ch["id"])
            db.add(new_ch)
    db.commit()

def get_channels(db: Session):
    return db.query(Channel).all()

@router.get("/channels")
def list_and_save_channels(db: Session = Depends(get_db)):
    response = Client.conversations_list()  # Slack API call
    channels = [{"id": ch["id"], "name": ch["name"]} for ch in response["channels"]]
    save_channels(db, channels)
    return get_channels(db)

@router.get("/users/fetch")
def fetch_and_save_users(db: Session = Depends(get_db)):
    response = Client.users_list()
    saved_users = []

    for u in response["members"]:
        user_in_db = db.query(Users).filter(Users.user_id == u["id"]).first()
        if not user_in_db:
            user_obj = Users(id=u["id"], name=u["name"], user_id=u["id"])
            db.add(user_obj)
            saved_users.append(u["name"])

    db.commit()
    return {"saved_users": saved_users}


@router.get("/users")
def list_users(db: Session = Depends(get_db)):
    users = db.query(Users).all()
    return {"users": [{"id": u.id, "name": u.name, "user_id": u.user_id} for u in users]}
    