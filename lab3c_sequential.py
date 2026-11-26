"""ADK - sequentiel : l'etat partage ("data") passe l'info d'une etape a l'autre."""
from google.adk.agents import LlmAgent, SequentialAgent
from adk_common import make_model, run

fetcher = LlmAgent(name="fact_finder", model=make_model(), output_key="data",
                   instruction="Liste cinq faits cles sur le sujet donne par l'utilisateur.")
summarizer = LlmAgent(name="summarizer", model=make_model(), output_key="summary",
                      instruction="Resume ces faits en trois phrases :\n{data}")

pipeline = SequentialAgent(name="pipeline", sub_agents=[fetcher, summarizer])

if __name__ == "__main__":
    run(pipeline, ["Les volcans"])
