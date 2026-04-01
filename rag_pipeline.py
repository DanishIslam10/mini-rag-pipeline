from app.retrieval.vector_retriever import get_retriever
from app.retrieval.multiquery_retriever import build_multiquery_retriever
from app.retrieval.contextual_compression_retriever import build_compression_retriever
from app.generation.answer_generator import generate_answer

def adaptive_rag_pipeline(query):

    base = get_retriever()

    compressor = build_compression_retriever(base)

    docs = compressor.invoke(query)

    # print(f"user's query:\n{query}")
    # print(f"retrieved documents:\n{docs}")

    answer = generate_answer(query=query,docs=docs)

    return {
        'result':answer
    }
