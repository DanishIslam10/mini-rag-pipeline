from app.indexing.ingestion import load_documents
from app.indexing.chunking import split_documents
from app.indexing.embedding_pipeline import create_vector_store

def run_indexing_pipeline(file_path):

    lang_docs = load_documents(file_path)
    splitted_docs = split_documents(lang_docs)
    db = create_vector_store(splitted_docs)

    return db

