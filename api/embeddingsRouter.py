from fastapi import APIRouter
from services.embeddingsService import embeddingsService


router = APIRouter()

@router.post('/api/embeddings', summary="Create Ebeddings by OpenAI")
async def embedding_router(chunk: str):

    response = embeddingsService(chunk=chunk)
    

    return response