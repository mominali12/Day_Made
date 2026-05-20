from agent_service.core import agent

def stream_agent_response(text: str):
    return agent.stream(
        {
            "messages": [
                {"role": "user", "content": text}
            ]
        },
        stream_mode="values",
        version="v2"
    )