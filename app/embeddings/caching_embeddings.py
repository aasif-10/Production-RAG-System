from langchain_chroma import Chroma
from langchain_classic.embeddings import CacheBackedEmbeddings
from langchain_classic.storage import LocalFileStore
from langchain_huggingface import HuggingFaceEmbeddings

from ..config import CHROMA_DIR, DATA_DIR
from .basic_embedding import build_rag_chain, load_chunks


def caching_embeddings():
    chunks = load_chunks()

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    store = LocalFileStore(str(DATA_DIR / "embedding_cache"))
    cached_embedder = CacheBackedEmbeddings.from_bytes_store(
        underlying_embeddings=embedding_model,
        document_embedding_cache=store,
        query_embedding_cache=True,
    )

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=cached_embedder,
        persist_directory=str(CHROMA_DIR),
    )

    rag_chain = build_rag_chain(vector_store)

    question = "What are the four evaluation metrics mentioned for classification tasks, and what do they measure?"
    response = rag_chain.invoke(question)
    print(f"Question: {question}\n")
    print(f"Answer: {response}\n")


if __name__ == "__main__":
    caching_embeddings()
