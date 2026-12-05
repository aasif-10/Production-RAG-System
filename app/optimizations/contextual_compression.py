from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import LLMChainExtractor
from langchain_groq import ChatGroq

from ..pipelines.rag_pipeline import create_vector_store


def contextual_compression():
    vector_store = create_vector_store()
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

    base_retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    compressor = LLMChainExtractor.from_llm(llm)

    compression_retriever = ContextualCompressionRetriever(
        base_compressor=compressor,
        base_retriever=base_retriever,
    )

    query = "What frameworks are used to build LLM applications?"

    compressed_docs = compression_retriever.invoke(query)

    print(f"Compressed context for: {query}\n")
    for index, document in enumerate(compressed_docs, start=1):
        source = document.metadata.get("source", "unknown")
        print(f"Document {index} ({source}):\n{document.page_content}\n")


if __name__ == "__main__":
    contextual_compression()
