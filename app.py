from slack_service.app import slack_app
from slack_service.handlers import register_handlers
from slack_bolt.adapter.socket_mode import SocketModeHandler
from config import SLACK_DM_SOCKET_TOKEN

print("Starting Slack app with the following configuration:")
print("Registering handlers...")

register_handlers(slack_app)

if __name__ == "__main__":
    SocketModeHandler(slack_app, SLACK_DM_SOCKET_TOKEN).start()