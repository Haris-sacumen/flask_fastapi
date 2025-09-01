from slack_sdk import WebClient
import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")

if not SLACK_BOT_TOKEN:
    raise ValueError("SLACK_BOT_TOKEN is missing! Add it to your .env file.")

Client = WebClient(token=SLACK_BOT_TOKEN)
