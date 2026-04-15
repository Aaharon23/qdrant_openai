from fastapi import FastAPI
from api.collectionRouter import router as api_collection_router
from api.embeddingsRouter import router as api_embeddings_router
from api.miscellaneousRouter import router as api_miscellaneous_router
from api.upsertRouter import router as api_upsert_router
from api.queryRouter import router as api_query_router
from api.assistentRouter import router as api_assistent_router


app =  FastAPI()

app.include_router(api_collection_router)
app.include_router(api_embeddings_router)
app.include_router(api_miscellaneous_router)
app.include_router(api_upsert_router)
app.include_router(api_query_router)
app.include_router(api_assistent_router)

