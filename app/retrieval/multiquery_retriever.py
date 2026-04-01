from langchain_classic.retrievers import MultiQueryRetriever
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

def build_multiquery_retriever(base_retriever):

    llm = ChatOpenAI(model='gpt-5-nano')

    return MultiQueryRetriever.from_llm(
        llm= llm,
        retriever = base_retriever,
    )