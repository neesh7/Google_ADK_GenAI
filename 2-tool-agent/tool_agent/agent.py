from google.adk.agents import Agent
from google.adk.tools import google_search
from datetime import datetime


def get_current_time() -> dict:
    """
    Get the current time in the format YYYY-MM-DD HH:MM:SS
    """
# adk always wraps the output into a dictionary so we would like to wrap them on our own so adk doesn't need to do extra works
    return {
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

root_agent = Agent(
    name="tool_agent",
    model="gemini-2.0-flash",
    description="Tool agent",
    instruction="""
    You are a helpful assistant that can use the following tools:
    - get_current_time
    """,
    # tools=[google_search], # This is built-in tool, even in case of built-in-tool we can use only 1 single tool
    tools=[get_current_time], # This is custom tool
    # tools=[google_search, get_current_time], # <--- Doesn't work, you can't mix both types of tooling only 1 tooling can be used
)
