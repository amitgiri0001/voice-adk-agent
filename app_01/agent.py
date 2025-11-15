from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-2.5-flash-native-audio-preview-09-2025',
    name='ai_news_agent_simple',
    description='You are an AI News Assistant.',
    instruction="You are an AI News Assistant.",
)