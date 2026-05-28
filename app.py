from slack_service.app import async_slack_app
from slack_service.handlers import register_async_handlers
from slack_bolt.adapter.socket_mode.async_handler import AsyncSocketModeHandler

from config import SLACK_DM_SOCKET_TOKEN

from agent_service.core import initialize_agents

async def startup_agents():
    print("Initializing agents...")
    await initialize_agents()

app = async_slack_app
register_async_handlers(async_slack_app)



print("Starting Slack app with the following configuration:")
print("Registering handlers...")

async def main():
    await startup_agents()
    print("Starting Socket Mode handler...")
    # SocketModeHandler(slack_app, SLACK_DM_SOCKET_TOKEN).start()
    handler = AsyncSocketModeHandler(app, SLACK_DM_SOCKET_TOKEN)
    await handler.start_async()

if __name__ == "__main__":
    import asyncio

    asyncio.run(main())