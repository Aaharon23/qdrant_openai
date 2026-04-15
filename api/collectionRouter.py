from fastapi import APIRouter
from services.collectionService import create_collection, list_collections, details_collection

router = APIRouter()

@router.post('/api/collection/create', summary="CRIA COLLECTION")

async def create_collection_router(collection_name: str):

    response = create_collection(collection_name= collection_name)

    return response


@router.get('/api/collection/list', summary="LISTA COLLECTIONS")
async def list_collections_router():

    response = list_collections()

    return response


@router.get('/api/collection/details', summary="DETALHES COLLECTIONS")
async def details_collection_router(collection_name: str):

    response = details_collection(collection_name=collection_name)

    return response
