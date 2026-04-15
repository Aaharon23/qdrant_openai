from fastapi import APIRouter, File, UploadFile, Form
from services.miscellaneousService import extract_text_from_pdf, split_text_into_chunks
from api.miscellaneousRouter import split_in_chunks_embeddings
from services.upsertService import upsertService
import json



router = APIRouter()

@router.post('/api/upsert/pdf', summary="UPSERT DE UM AQUIVO PDF")
async def upsert(filepdf: UploadFile = File(...), metadata: str = Form(default="{}")):

    textfromPDF = extract_text_from_pdf(filepdf)
    chunk_list = split_text_into_chunks(text=textfromPDF)
    chunklistEmbeddings = await split_in_chunks_embeddings(text=textfromPDF)
    metadata_dict = json.loads(metadata)
    response = upsertService(embeddings=chunklistEmbeddings, chunks=chunk_list, metadata=metadata_dict)

    return response