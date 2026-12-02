import os
import openai
from dotenv import load_dotenv

def getModel():
    load_dotenv("chatbot.env", override=True)
    API_HOST = os.getenv("API_HOST", "github")

    if API_HOST == "ollama":
        client = openai.OpenAI(
            base_url=os.environ["OLLAMA_ENDPOINT"],
            api_key="nokeyneeded"
        )
        MODEL_NAME = os.environ["OLLAMA_MODEL"]
    else:
        raise ValueError(f"API_HOST no soportado: {API_HOST}")

    return client, MODEL_NAME