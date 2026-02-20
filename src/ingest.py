import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector

load_dotenv()

PDF_PATH = os.getenv("PDF_PATH")

CONNECTION_STRING = os.getenv("CONNECTION_STRING")
COLLECTION_NAME = os.getenv("COLLECTION_NAME")


def ingest_pdf():
    if not PDF_PATH:
        print("Erro: PDF_PATH não definido no .env")
        return

    if not os.path.exists(PDF_PATH):
        print(f"Erro: Arquivo não encontrado: {PDF_PATH}")
        return

    print(f"Carregando PDF: {PDF_PATH}")

    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()
    print(f"PDF carregado: {len(documents)} páginas")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Chunks criados: {len(chunks)}")

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )

    PGVector.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        connection=CONNECTION_STRING,
        pre_delete_collection=True,
        use_jsonb=True,
    )

    print(f"Ingestão concluída! {len(chunks)} chunks armazenados no banco de dados.")


if __name__ == "__main__":
    ingest_pdf()
