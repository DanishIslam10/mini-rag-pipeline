from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

def get_retriever():

    embedding_model = OpenAIEmbeddings(model="text-embedding-3-small")

    db = Chroma(
        embedding_function=embedding_model,
        persist_directory="data/chroma_db",
    )

    return db.as_retriever(search_kwargs={'k':10})