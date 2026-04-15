from fastapi import APIRouter
from services.queryService import query_hybrid

router = APIRouter()

@router.post('/api/query/hybrid', summary="Query híbrida no database vector")
async def query(search: str):
    response = query_hybrid(search=search)
    return response