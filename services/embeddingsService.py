from services.autenticationService import autentication_openai

cliente_openai = autentication_openai()

def embeddingsService(chunk: str):

    embeddings = cliente_openai.embeddings.create(
        model="text-embedding-3-small",
        input=chunk
    )

    response = embeddings.model_dump()
    vector = response["data"][0]["embedding"]

    return vector