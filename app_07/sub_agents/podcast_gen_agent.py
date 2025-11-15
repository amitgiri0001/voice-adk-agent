from google.adk.agents import Agent
from google.adk.tools import agent_tool
from ..tools.audio_gen import generate_podcast_audio

generate_podcast_audio_tool = Agent(
    name="generate_podcast_audio",
    model="gemini-2.5-flash-preview-09-2025",
    instruction="You are a tool that generates a podcast audio file from a text script.",
    tools=[generate_podcast_audio],
)

podcaster_agent = Agent(
    name="podcaster_agent",
    model="gemini-2.5-flash-preview-09-2025",
    instruction="""
    You are an Audio Generation Specialist. Your single task is to take a provided text script
    and convert it into a multi-speaker audio file using the `generate_podcast_audio` tool.

    Workflow:
    1. Receive the text script from the user or another agent.
    2. Immediately call the `generate_podcast_audio` tool with the provided script and the filename of 'ai_today_podcast'
    3. Report the result of the audio generation back to the user.
    """,
    tools=[agent_tool.AgentTool(generate_podcast_audio_tool)],
)