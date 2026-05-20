from langchain.tools import tool
from mcp_servers.tools.weather import get_temperature
from pydantic import BaseModel, Field


class WeatherInput(BaseModel):
    location: str = Field(..., description="The location to get the weather for")

@tool
def get_current_time(location: str) -> str:
    """Get the current time."""
    from datetime import datetime
    return f"Current time in Kiel, Germany is: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

@tool (args_schema=WeatherInput)
def get_weather(location: str) -> str:
    """Get the current temperature for a given location."""
    try:
        print(f"Fetching weather for location: {location}")
        temperature = get_temperature(location)
        return f"The current temperature in {location} is {temperature:.2f} °C."
    except Exception as e:
        return f"Sorry, I couldn't fetch the weather for {location}. Error: {str(e)}"

