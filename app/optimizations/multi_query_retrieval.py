from langchain_classic.retrievers import MultiQueryRetriever
from langchain_groq import ChatGroq

from ..pipelines.rag_pipeline import create_vector_store


def multi_query_retrieval():
    vector_store = create_vector_store()
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

    base_retriever = vector_store.as_retriever(
        search_type="similarity", search_kwargs={"k": 3}
    )
    multi_query_retriever = MultiQueryRetriever.from_llm(
        retriever=base_retriever,
        llm=llm,
    )

    query = input("Enter your question: ")
    normal_docs = base_retriever.invoke(query)
    multi_docs = multi_query_retriever.invoke(query)

    print("\n--- NORMAL RETRIEVAL ---")
    for document in normal_docs:
        print(document.page_content)

    print("\n--- MULTI-QUERY RETRIEVAL ---")
    for document in multi_docs:
        print(document.page_content)

    print("\nNormal documents:", len(normal_docs))
    print("Multi-query documents:", len(multi_docs))


if __name__ == "__main__":
    multi_query_retrieval()
