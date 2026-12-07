from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from ..config import DATA_DIR
from .basic_embedding import build_rag_chain, create_vector_store


def ask_with_semantic_cache(
    question: str,
    rag_chain,
    semantic_cache: Chroma,
    similarity_threshold: float = 0.80,
) -> str:
    matches = semantic_cache.similarity_search_with_relevance_scores(question, k=1)
    if matches:
        doc, score = matches[0]
        if score >= similarity_threshold:
            print(f"[Cache HIT | score={score:.2f}] Matched: {doc.page_content}")
            return doc.metadata["answer"]

    print("[Cache MISS] Running RAG chain...")
    answer = rag_chain.invoke(question)
    semantic_cache.add_texts([question], metadatas=[{"answer": answer}])
    return answer


def semantic_hashing():
    vector_store = create_vector_store()
    rag_chain = build_rag_chain(vector_store)

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    semantic_cache = Chroma(
        collection_name="semantic_query_cache",
        embedding_function=embedding_model,
        persist_directory=str(DATA_DIR / "semantic_cache_db"),
        collection_configuration={"hnsw": {"space": "cosine"}},
    )

    queries = [
        "What are the four evaluation metrics mentioned for classification tasks, and what do they measure?",
        "Which 4 classification evaluation metrics are described and what does each measure?",
    ]

    for question in queries:
        print(f"\nQuestion: {question}")
        answer = ask_with_semantic_cache(question, rag_chain, semantic_cache)
        print(f"Answer: {answer}")


if __name__ == "__main__":
    semantic_hashing()
