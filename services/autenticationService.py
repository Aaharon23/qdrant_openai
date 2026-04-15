from qdrant_client import QdrantClient, models
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

def autentication_qdrant():
    client = QdrantClient(url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY"))

    return client



def autentication_openai():
    cliente_openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    return cliente_openai




