from dotenv import load_dotenv
import os
from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search
load_dotenv()
print("API Key loaded:", os.getenv("GOOGLE_API_KEY") is not None)
# Mock tool implementation
def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city."""
    return {"status": "success", "city": city, "time": "10:30 AM"}

root_agent = Agent(
    model='gemini-2.5-flash-lite',
    name='root_agent',
    description="Tells the current time in a specified city.",
    instruction="You are a time-reporting agent. "
        "When the user asks for the current time in any city, "
        "use the `google_search` tool to look it up and respond **only** with the time itself. "
        "Do not include any explanations, notes, or additional text. "
        "Your reply must be short and formatted as just the local time, e.g.: '10:42 PM'.",
    tools=[google_search],
)