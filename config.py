import os
from dotenv import load_dotenv

load_dotenv()

SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
SLACK_DM_SOCKET_TOKEN = os.getenv("SLACK_DM_SOCKET_TOKEN")