from services.autenticationService import autentication_qdrant, models
from services.embeddingsService import embeddingsService
from collections import Counter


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


def query_simples(search: str):
    try:
        dense_vector = embeddingsService(chunk=search)

        results = client.query_points(
            collection_name="prop",
            query=dense_vector,
            using="dense",
            limit=5,
        )

        texts = [point.payload.get("text", "") for point in results.points]
        return " ".join(texts)
    except Exception as e:
        return str(e)


def query_hybrid(search: str):
    try:
        dense_vector = embeddingsService(chunk=search)
        sparse_vector = _text_to_sparse(search)

        results = client.query_points(
            collection_name="prop",
            prefetch=[
                models.Prefetch(
                    query=sparse_vector,
                    using="sparse",
                    limit=20,
                ),
                models.Prefetch(
                    query=dense_vector,
                    using="dense",
                    limit=20,
                ),
            ],
            query=models.FusionQuery(fusion=models.Fusion.RRF),
        )

        return results.model_dump()
    except Exception as e:
        return {"erro": str(e)}

