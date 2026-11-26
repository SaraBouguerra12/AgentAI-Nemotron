"""Lab 2 : CrewAI - chercheur -> redacteur -> editeur (critique-relecteur)."""
from crewai import Agent, Task, Crew, Process, LLM
from common import API_KEY, BASE_URL, MODEL

llm = LLM(model=f"openai/{MODEL}", base_url=BASE_URL, api_key=API_KEY, temperature=0.6)

researcher = Agent(
    role="Senior Research Analyst",
    goal="Identifier et resumer les tendances cles de l'IA",
    backstory="Analyste experimente, rigoureux, qui va droit a l'essentiel.",
    llm=llm, verbose=True,
)
writer = Agent(
    role="Technical Content Writer",
    goal="Transformer une recherche en article de blog clair et engageant",
    backstory="Redacteur technique qui rend les sujets complexes accessibles.",
    llm=llm, verbose=True,
)
editor = Agent(
    role="Senior Editor",
    goal="Relire le brouillon, corriger et ameliorer clarte, ton et structure",
    backstory="Editeur exigeant, oeil de lynx pour les faiblesses d'un texte.",
    llm=llm, verbose=True,
)

research_task = Task(
    description="Resume les 3 principales tendances de l'IA actuellement.",
    expected_output="Liste de 3 tendances, chacune avec 2-3 phrases d'explication.",
    agent=researcher,
)
writing_task = Task(
    description="A partir de la recherche, ecris un article de blog d'environ 500 mots.",
    expected_output="Un article de blog d'environ 500 mots, avec titre et paragraphes.",
    agent=writer,
    context=[research_task],          # le redacteur recoit la sortie du chercheur
)
review_task = Task(                    # Partie 2 : le critique
    description="Relis l'article : liste les problemes, puis fournis la version corrigee finale.",
    expected_output="Courte liste de remarques puis l'article final corrige.",
    agent=editor,
    context=[writing_task],
)

crew = Crew(
    agents=[researcher, writer, editor],
    tasks=[research_task, writing_task, review_task],
    process=Process.sequential,
    verbose=True,
)

if __name__ == "__main__":
    print(crew.kickoff())
