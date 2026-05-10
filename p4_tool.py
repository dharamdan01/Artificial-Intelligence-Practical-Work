from agents import Agent, Runner, function_tool, RunContextWrapper
import asyncio
from p4_connection import config
from dataclasses import dataclass

@dataclass
class StudentInfo:
    name: str
    uid: int

@function_tool
async def fetch_student_grade(wrapper: RunContextWrapper[StudentInfo]) -> str:
    return f"Student {wrapper.context.name} has secured an A grade in Artificial Intelligence."

async def main():
    student_info = StudentInfo(name="Dharam Dan", uid=101)
    agent = Agent[StudentInfo](
        name="Assistant",
        instructions="Use the fetch_student_grade tool to get the student's grade.",
        tools=[fetch_student_grade]
    )
    result = await Runner.run(
        starting_agent=agent,
        input="What is the grade of the student?",
        context=student_info,
        run_config=config
    )
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
