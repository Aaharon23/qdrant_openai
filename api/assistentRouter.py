from fastapi import APIRouter
from services.queryService import query_hybrid
from services.assistentService import assistent_question

router = APIRouter()


@router.post('/api/assistant/query', summary="Query the database vector simple and return a intelligent response")
async def assistant_query(search: str):

    response_dbvectorextract = query_hybrid(search=search)

    response = assistent_question(question=search, shortextract=response_dbvectorextract)

    return response