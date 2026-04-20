import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
load_dotenv()

def document_loader(file_path):
    loader = PyPDFLoader(
        file_path=file_path
    )
    return loader.load()

def text_splitter(documents):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(documents)
    return chunks;

def text_embedding(chunks):
    embedding = OpenAIEmbeddings(model = "text-embedding-3-small",
                                  openai_api_key=os.getenv("OPENAI_API_KEY")  )
    cromadb= Chroma(collection_name="chroma-db-collection", embedding_function=embedding, persist_directory="crhoma_db")
   



if __name__ == "__main__":
    pdf_file ="RAG.pdf"
    document = document_loader(pdf_file)
    chunks = text_splitter(document)
    text_embedding(chunks)

    