import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.environ["NVIDIA_API_KEY"]
BASE_URL = os.getenv("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1")
MODEL = os.environ["NEMOTRON_MODEL"]

# Les bibliotheques basees sur LiteLLM (CrewAI, ADK) lisent ces variables :
# le prefixe "openai/" + cette adresse = on parle a NVIDIA avec le format OpenAI.
os.environ["OPENAI_API_KEY"] = API_KEY
os.environ["OPENAI_API_BASE"] = BASE_URL
os.environ["OPENAI_BASE_URL"] = BASE_URL
