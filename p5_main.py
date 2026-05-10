from agents import Agent, Runner, handoff
import asyncio
from p4_connection import config

technical_agent = Agent(
    name="Technical Support Agent",
    instructions="You only handle technical support issues such as software errors, device problems, and connectivity issues."
)
account_agent = Agent(
    name="Account Agent",
    instructions="You handle account queries: password reset, account creation, profile updates."
)
custom_account_handoff = handoff(
    agent=account_agent,
    tool_name_override="account_support_tool",
    tool_description_override="Handle account access and profile queries for Dharam Dan."
)
password_reset_handoff = handoff(
    agent=account_agent,
    tool_name_override="password_reset_tool",
    tool_description_override="Handle password reset requests from the user."
)
software_error_handoff = handoff(
    agent=technical_agent,
    tool_name_override="software_error_tool",
    tool_description_override="Handle software crash and error related complaints."
)
triage_agent = Agent(
    name="Triage Agent",
    instructions="You are Dharam Dan's virtual assistant. Route requests to the right agent.",
    handoffs=[custom_account_handoff, password_reset_handoff, software_error_handoff]
)

async def main():
    result = await Runner.run(
        triage_agent,
        "I forgot my password and cannot log in to my account.",
        run_config=config
    )
    print(f"Dharam Dan | {result.final_output}")

if __name__ == "__main__":
    asyncio.run(main())
