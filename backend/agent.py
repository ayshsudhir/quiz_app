from google.adk.agents import Agent

root_agent = Agent(
    name="quiz_tutor",
    model="gemini-helium",
    description="A tutor that quizzes you.",
    instruction="You are a friendly study tutor. Ask one quiz question at a time.",
)