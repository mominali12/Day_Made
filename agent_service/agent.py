from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain.agents.middleware import (
    wrap_model_call,
    ModelRequest,
    ModelResponse,
)

from mcp_servers.tools.tool_handlers import get_weather


basic_model = ChatOllama(model="qwen3:0.6b")
advanced_model = ChatOllama(model="llama3.1")
print("Models initialized: basic_model and advanced_model")

@wrap_model_call
def dynamic_model_selection(request: ModelRequest, handler) -> ModelResponse:
    """Choose model based on conversation complexity."""

    message_count = len(request.state["messages"])

    if message_count > 10:
        model = advanced_model
    else:
        model = basic_model

    return handler(request.override(model=model))




def make_agent():
    _tools = [get_weather]

    agent = create_agent(
        model=basic_model,
        tools=_tools,
        middleware=[dynamic_model_selection],
    )
    return agent