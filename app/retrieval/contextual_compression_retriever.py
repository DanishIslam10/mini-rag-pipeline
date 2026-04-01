from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import LLMChainExtractor
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

def build_compression_retriever(retriever):
    llm = ChatOpenAI(model='gpt-5-nano')
    compressor = LLMChainExtractor.from_llm(llm)

    return ContextualCompressionRetriever(
        base_retriever=retriever,
        base_compressor=compressor
    )