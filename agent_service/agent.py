from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain.agents.middleware import (
    wrap_model_call,
    ModelRequest,
    ModelResponse,
)

from pydantic import BaseModel, Field
from langchain.agents.structured_output import ToolStrategy
import agent_service.agent_utils as agent_utils
import json
from pathlib import Path


from langchain_mcp_adapters.client import MultiServerMCPClient

from mcp_servers.tools.tool_handlers import get_weather

import json

from datetime import datetime

basic_model = ChatOllama(model="qwen3.5:0.8b")
advanced_model = ChatOllama(model="llama3.1")
print("Models initialized: basic_model and advanced_model")

with open("/Users/mominali/personal/learning/opencampus/LLMs_to_agenticAI/homework_repo/Project/Day_Made/mcp_servers/mcp_config/mcp_servers_file.json", "r") as f:
    mcp_config = json.load(f)
    print(f"Loaded MCP config: {mcp_config}")


class AnswerInfo(BaseModel):
    status: str = Field(description="The name of the person")
    response: str = Field(description="The name of the person")
    error: str = Field(description="The name of the person")


@wrap_model_call
async def dynamic_model_selection(request: ModelRequest, handler) -> ModelResponse:
    """Choose model based on conversation complexity."""

    message_count = len(request.state["messages"])
    print(
        f"\n\n{'|'*50}Model selection middleware: message count = {message_count}{'|'*50}\n\n")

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

def load_prompt(name: str, **kwargs) -> str:
    """
    Load a prompt from the prompts/ directory and fill in any variables.
    
    Usage:
        load_prompt("scheduling_agent", today_date="2026-06-09", user_timezone="Europe/Berlin")
    """
    path = Path(__file__).parent / "prompts" / f"{name}.md"
    template = path.read_text(encoding="utf-8")
    
    # Fill in variables if any were passed
    if kwargs:
        template = template.format(**kwargs)
    
    return template


async def make_async_agent():
    client = MultiServerMCPClient(mcp_config)

    tools = await client.get_tools()
    for tool in tools:
        print("\n====================")
        print("Tool:", tool.name)
        print(json.dumps(tool.args_schema, indent=2))

    tools = [tool for tool in tools if any(substring in tool.name for substring in [
                                           'search', 'create', 'get', 'delete'])]
    for tool in tools:
        print(f"Loaded tool: {tool.name}")


    # Build the system prompt at runtime
    SYSTEM_PROMPT = load_prompt(
        "scheduling_agent",
        today_date=datetime.now().strftime("%Y-%m-%d"),
        user_timezone="Europe/Berlin"
    )

    agent = create_agent(
        model=basic_model,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
        middleware=[dynamic_model_selection],
        response_format=ToolStrategy(AnswerInfo),
    )
    return agent
