from services.autenticationService import autentication_qdrant, models
from collections import Counter
import uuid

client = autentication_qdrant()


def _text_to_sparse(text: str) -> models.SparseVector:
    words = text.lower().split()
    word_counts = Counter(words)
    merged = {}
    for word, count in word_counts.items():
        idx = abs(hash(word)) % 100000
        merged[idx] = merged.get(idx, 0) + float(count)
    indices = list(merged.keys())
    values = list(merged.values())
    return models.SparseVector(indices=indices, values=values)


def upsertService(embeddings: list, chunks: list, metadata: dict = None):
    try:
        collection = client.get_collection("prop")

        points = []
        metadata = metadata or {}

        for i, chunk_units in enumerate(embeddings):
            text = chunks[i] if i < len(chunks) else ""
            payload = {**metadata, "text": text}
            point = models.PointStruct(
                id=str(uuid.uuid4()),
                vector={
                    "dense": chunk_units,
                    "sparse": _text_to_sparse(text)
                },
                payload=payload
            )
            points.append(point)

        response = client.upsert(collection_name="prop", points=points)
        return response
        
    except Exception as e:
        return {"erro": str(e)}



