from sqlalchemy import Column, String
from app.database import Base

class Channel(Base):
    __tablename__ = "channels"
    id = Column(String(50), primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    slack_id = Column(String(50), unique=True, nullable=False)  

class Users(Base):
    __tablename__ = "users"
    id = Column(String(50), primary_key=True, index=True)  # DB PK
    name = Column(String(100), nullable=False)
    user_id = Column(String(50), unique=True, nullable=False)