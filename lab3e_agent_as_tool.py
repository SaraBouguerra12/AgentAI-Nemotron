"""ADK - agent comme outil : le parent garde la main et recoit le resultat."""
from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool
from adk_common import make_model, run

def generate_image(prompt: str) -> dict:
    """Genere une image (simulee) et retourne son lien."""
    return {"image_url": "https://example.com/images/" + prompt.replace(" ", "_")[:40] + ".png"}

image_generator = LlmAgent(
    name="image_generator", model=make_model(), tools=[generate_image],
    description="Genere une image a partir d'un prompt.",
    instruction="Utilise l'outil generate_image avec le prompt recu et rapporte le lien obtenu.")

artist = LlmAgent(
    name="artist", model=make_model(),
    instruction=("Tu es un artiste. Pour toute demande d'image, appelle l'outil image_generator "
                 "avec un prompt detaille, puis presente le lien a l'utilisateur."),
    tools=[AgentTool(agent=image_generator)],
)

if __name__ == "__main__":
    run(artist, ["Dessine un chat astronaute sur la lune"])
