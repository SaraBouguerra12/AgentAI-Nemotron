"""ADK - parallele : deux fetchers en meme temps, puis fusion par un redacteur."""
from google.adk.agents import LlmAgent, ParallelAgent, SequentialAgent
from adk_common import make_model, run

def get_weather(city: str) -> dict:
    """Retourne la meteo (simulee) d'une ville."""
    return {"city": city, "forecast": "ensoleille, 22 C"}

def get_news(topic: str) -> dict:
    """Retourne des titres d'actualite (simules) sur un sujet."""
    return {"topic": topic, "headlines": [f"Nouvelle percee dans {topic}", f"{topic} : les marches reagissent"]}

weather_fetcher = LlmAgent(
    name="weather_fetcher", model=make_model(), tools=[get_weather], output_key="weather",
    instruction="La demande est 'ville, sujet'. Appelle get_weather avec la ville et resume le resultat.")
news_fetcher = LlmAgent(
    name="news_fetcher", model=make_model(), tools=[get_news], output_key="news",
    instruction="La demande est 'ville, sujet'. Appelle get_news avec le sujet et resume le resultat.")

fan_out = ParallelAgent(name="fan_out", sub_agents=[weather_fetcher, news_fetcher])
writer = LlmAgent(name="briefing_writer", model=make_model(),
                  instruction="Redige un court briefing a partir de :\nMeteo : {weather}\nActualites : {news}")

root = SequentialAgent(name="briefing", sub_agents=[fan_out, writer])

if __name__ == "__main__":
    run(root, ["Paris, artificial intelligence"])
