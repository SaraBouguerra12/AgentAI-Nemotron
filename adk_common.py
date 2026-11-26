import asyncio
from google.adk.models.lite_llm import LiteLlm
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from common import API_KEY, BASE_URL, MODEL

def make_model():
    return LiteLlm(model=f"openai/{MODEL}", api_base=BASE_URL, api_key=API_KEY)

async def _run(agent, messages, state=None):
    svc = InMemorySessionService()
    runner = Runner(agent=agent, app_name="lab", session_service=svc)
    session = await svc.create_session(app_name="lab", user_id="u", state=state or {})
    for msg in messages:
        print(f"\n>>> Utilisateur : {msg}")
        content = types.Content(role="user", parts=[types.Part(text=msg)])
        async for ev in runner.run_async(user_id="u", session_id=session.id, new_message=content):
            if ev.content and ev.content.parts:
                text = "".join(p.text or "" for p in ev.content.parts)
                if text.strip():
                    print(f"[{ev.author}] {text.strip()}")
    final = await svc.get_session(app_name="lab", user_id="u", session_id=session.id)
    print("\n--- ETAT FINAL DE LA SESSION ---")
    for k, v in final.state.items():
        print(f"{k} = {v}")

def run(agent, messages, state=None):
    asyncio.run(_run(agent, messages, state))
