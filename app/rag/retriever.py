from langchain_chroma import Chroma
from langchain_core.vectorstores import VectorStoreRetriever


def get_retriever(vector_store: Chroma) -> VectorStoreRetriever:
    """
    Create a similarity retriever from the given Chroma vector store.

    :param vector_store: Chroma vector store to build the retriever from.
    :return: Similarity-search retriever configured with k=3.
    """
    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3},
    )
