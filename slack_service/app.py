from slack_bolt import App
from slack_bolt.async_app import AsyncApp
from config import SLACK_BOT_TOKEN

# slack_app = App(token=SLACK_BOT_TOKEN)
async_slack_app = AsyncApp(token=SLACK_BOT_TOKEN)