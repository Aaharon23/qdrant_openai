from  PyPDF2  import  PdfReader
from fastapi import UploadFile
from io import BytesIO


def extract_text_from_pdf(filepdf: UploadFile):

    #Ler o PDF - Binário
    pdf_byte = filepdf.file.read()

    #Cria o PDF reader
    pdf_stream = BytesIO(pdf_byte)

    readerPDF = PdfReader(pdf_stream)

    texto = ""
    for page in readerPDF.pages:
        texto += page.extract_text()

    return texto


#FUNÇÃO SPLIT OVERLAB DOS CHUNKS
def split_text_into_chunks(text: str, chunk_size=1000, overlap=200)-> list:
    chunks =[]
    for i in range(0, len(text), chunk_size - overlap):
        chunks.append(text[i:i + chunk_size])

    return chunks
