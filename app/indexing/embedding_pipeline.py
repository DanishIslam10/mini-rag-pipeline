from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

def create_vector_store(docs):

    embedding_model = OpenAIEmbeddings(model="text-embedding-3-small")

    db = Chroma.from_documents(
        documents=docs,
        embedding=embedding_model,
        persist_directory="data/chroma_db"
    )

    # print(f"Embedding saved to db:\n{db}")

    return db