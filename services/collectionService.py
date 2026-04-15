from services.autenticationService import autentication_qdrant, models


client = autentication_qdrant()

def create_collection(collection_name: str):

    response = client.create_collection(
    collection_name=collection_name,
    vectors_config={
        "dense": models.VectorParams(size=1536, distance=models.Distance.COSINE)
    },
    sparse_vectors_config={
        "sparse": models.SparseVectorParams()
    },
    )


    return response


def list_collections():

    response = client.get_collections()

    return  response.model_dump()


def details_collection(collection_name: str):
    response = client.get_collection(collection_name=collection_name)

    return response.model_dump()