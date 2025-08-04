from dotenv import load_dotenv
import os
from crewai import Task, Crew
from app.Agents.test_agent import get_testcase_agent

load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENROUTER_API_KEY")
os.environ["OPENAI_BASE_URL"] = os.getenv("OPENROUTER_BASE_URL")

def generate_testcase(prompt: str) -> str:
    agent = get_testcase_agent()

    task = Task(
        description=f"Generate test case for: {prompt}",
        expected_output="Detailed test case in insurance format with title, preconditions, steps, and expected results.",
        agent=agent
    )

    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=True
    )

    result = crew.kickoff()
    return result
