from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain.agents.middleware import (
    wrap_model_call,
    ModelRequest,
    ModelResponse,
)

from langchain_mcp_adapters.client import MultiServerMCPClient

from mcp_servers.tools.tool_handlers import get_weather

import json 

basic_model = ChatOllama(model="qwen3:0.6b")
advanced_model = ChatOllama(model="llama3.1")
print("Models initialized: basic_model and advanced_model")

with open("/Users/mominali/personal/learning/opencampus/LLMs_to_agenticAI/homework_repo/Project/Day_Made/mcp_servers/mcp_config/mcp_servers_file.json", "r") as f:
    mcp_config = json.load(f)
    print(f"Loaded MCP config: {mcp_config}")


@wrap_model_call
async def dynamic_model_selection(request: ModelRequest, handler) -> ModelResponse:
    """Choose model based on conversation complexity."""

    message_count = len(request.state["messages"])

    if message_count > 10:
        model = advanced_model
    else:
        model = basic_model

    return await handler(request.override(model=model))


def make_agent():
    _tools = [get_weather]

    agent = create_agent(
        model=basic_model,
        tools=_tools,
        middleware=[dynamic_model_selection],
    )
    return agent

async def make_async_agent():
    client = MultiServerMCPClient(mcp_config)

    tools = await client.get_tools()
    tools = [tool for tool in tools if any(substring in tool.name for substring in ['search', 'create', 'get', 'delete'])]
    for tool in tools:
        print(f"Loaded tool: {tool.name}")

    agent = create_agent(
        model=basic_model,
        tools=tools,
        middleware=[dynamic_model_selection],
    )
    return agent