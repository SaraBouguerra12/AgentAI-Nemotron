"""ADK - boucle : le LLM propose, le code verifie (<= 8 mots)."""
from typing import AsyncGenerator
from google.adk.agents import LlmAgent, BaseAgent, LoopAgent
from google.adk.agents.invocation_context import InvocationContext
from google.adk.events import Event, EventActions
from adk_common import make_model, run

proposer = LlmAgent(
    name="proposer", model=make_model(), output_key="slogan",
    instruction=("Slogan actuel : {slogan}\n"
                 "Propose une version plus courte, avec un maximum de 8 mots. "
                 "Reponds UNIQUEMENT avec le slogan."),
)

class WordCounter(BaseAgent):
    async def _run_async_impl(self, ctx: InvocationContext) -> AsyncGenerator[Event, None]:
        slogan = str(ctx.session.state.get("slogan", ""))
        n = len(slogan.split())
        print(f"   [compteur] {n} mots -> {'OK, stop' if n <= 8 else 'encore trop long'}")
        # escalate=True signale a la boucle de s'arreter
        yield Event(author=self.name, actions=EventActions(escalate=(n <= 8)))

loop = LoopAgent(name="shorten_loop", sub_agents=[proposer, WordCounter(name="counter")],
                 max_iterations=5)

if __name__ == "__main__":
    start = ("Apprenez l'intelligence artificielle de zero avec notre cours complet "
             "pratique concu pour tous les niveaux")
    run(loop, ["Raccourcis le slogan."], state={"slogan": start})
