import os
from dotenv import load_dotenv
from picoagents import Agent, OpenAIChatCompletionClient

load_dotenv()
OPEN_API_KEY = os.getenv("OPEN_API_KEY")

def get_weatgher(location: str) -> str:
    """Get current weather for a given location"""
    return f"The weather in {location} is sunny, 75F"


# Create an agent - that's it!
agent = Agent(
    name = "assistant",
    description="You' are a helpful assistant",
    model_client=OpenAIChatCompletionClient(
        model='gpt-4.1-mini',
        api_key=OPEN_API_KEY)
)


# Usee the agent
async for event in agent.run_stream("What's the weather in Paris"):
    print(event)