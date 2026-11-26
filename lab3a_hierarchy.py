"""ADK - hierarchie : un coordinateur delegue a un agent LLM ou a un agent sans LLM."""
from typing import AsyncGenerator
from google.adk.agents import LlmAgent, BaseAgent
from google.adk.agents.invocation_context import InvocationContext
from google.adk.events import Event
from google.genai import types
from adk_common import make_model, run

class TaskExecutor(BaseAgent):
    """Agent 'code pur' : aucun LLM, un travail fixe."""
    async def _run_async_impl(self, ctx: InvocationContext) -> AsyncGenerator[Event, None]:
        yield Event(author=self.name,
                    content=types.Content(role="model",
                    parts=[types.Part(text="Sauvegarde nocturne terminee (travail predefini).")]))

greeter = LlmAgent(name="greeter", model=make_model(),
                   description="Repond aux salutations de facon chaleureuse.",
                   instruction="Salue l'utilisateur chaleureusement, en une phrase.")

executor = TaskExecutor(name="task_executor",
                        description="Execute un travail predefini, par ex. la sauvegarde nocturne.")

coordinator = LlmAgent(
    name="coordinator", model=make_model(),
    instruction="Delegue chaque demande au sous-agent le plus adapte d'apres sa description.",
    sub_agents=[greeter, executor],
)

if __name__ == "__main__":
    run(coordinator, ["Please greet me", "Run the nightly backup"])
