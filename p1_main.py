from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig, Runner
from dotenv import load_dotenv
import os

load_dotenv(override=True)
gemini_api = os.getenv("GEMINI_API")

external_client = AsyncOpenAI(
    api_key=gemini_api,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)
config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)
agent = Agent(
    name="Translator",
    instructions="You are a helpful translator. Translate English into simple Urdu. Start every response with 'Dharam Dan:'"
)
response = Runner.run_sync(
    agent,
    input="My name is Dharam Dan and I am studying Artificial Intelligence.",
    run_config=config
)
print(response.final_output)
