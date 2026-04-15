from fastapi import APIRouter, File, UploadFile
from services.miscellaneousService import extract_text_from_pdf, split_text_into_chunks
from services.embeddingsService import embeddingsService

router = APIRouter()

@router.post('/api/miscellaneous/pdf', summary="Extrai texto do PDF")
async def pdf_to_text(filepdf: UploadFile = File(...)):
    
    response = extract_text_from_pdf(filepdf)

    return response

@router.post('/api/miscellaneous/split_in_chunks', summary="SPLIT TEXTO EM CHUNKS")
async def split_in_chunks_simples(text: str):

    response = split_text_into_chunks(text=text)

    return response


@router.post('/api/miscellaneous/split_in_chunks_embeddings', summary="TEXTO PARA CRIAR LISTA DE EMBEDDINGS")
async def split_in_chunks_embeddings(text: str):

    chunk_list = split_text_into_chunks(text=text)
    try:
        embeddings = []

        for chunk in chunk_list:
            embeddings.append(embeddingsService(chunk=chunk))
        return embeddings    
    except Exception as e:
        return {"erro": str(e)}
    