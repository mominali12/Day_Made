import agent_service.core  as core

def stream_agent_response(text: str):
    return core.agent.stream(
        {
            "messages": [
                {"role": "user", "content": text}
            ]
        },
        stream_mode="values",
        version="v2"
    )

async def stream_async_agent_response(text: str):
    if core.async_agent is None:
        raise RuntimeError("Async agent not initialized")
    
    return core.async_agent.astream(
        {
            "messages": [{"role": "user", "content": text}]
        },
        stream_mode="values",
        version="v2"
    )