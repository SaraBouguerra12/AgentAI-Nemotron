"""Labs 0-1 : SDK OpenAI + mode reflexion de Nemotron (raisonnement affiche a part)."""
from openai import OpenAI
from common import API_KEY, BASE_URL, MODEL

client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

stream = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Pourquoi le ciel est-il bleu ? Reponds en 3 phrases."}],
    temperature=0.6,
    max_tokens=2048,
    # Active la reflexion (le nom du parametre peut varier selon le modele : voir sa page "Model Card")
    extra_body={"chat_template_kwargs": {"enable_thinking": True}},
    stream=True,
)

print("=== RAISONNEMENT ===")
answer_started = False
for chunk in stream:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    reasoning = getattr(delta, "reasoning_content", None) or getattr(delta, "reasoning", None)
    if reasoning:
        print(reasoning, end="", flush=True)
    if delta.content:
        if not answer_started:
            print("\n\n=== REPONSE ===")
            answer_started = True
        print(delta.content, end="", flush=True)
print()
