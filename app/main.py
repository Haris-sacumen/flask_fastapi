from fastapi import FastAPI
from app.slack.routes import router as slack_router
from app.database import Base, engine

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI + Slack + MySQL")

# Register routes
app.include_router(slack_router, prefix="/slack", tags=["Slack"])
