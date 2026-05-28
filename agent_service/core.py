from agent_service.agent import make_agent, make_async_agent

agent = make_agent()
async_agent = None

async def initialize_agents():
    global async_agent
    async_agent = await make_async_agent()