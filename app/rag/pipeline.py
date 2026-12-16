from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from app.clients.llm import init_llm
from app.rag.retriever import get_retriever
from app.rag.vector_store import get_vector_store


def rag_pipeline(document_bytes: bytes, user_query: str, file_type: str) -> str:
    """
    Ingest company document bytes and answer a user query using the RAG chain.

    :param document_bytes: Raw bytes of the uploaded company document.
    :param user_query: Question to answer from the document.
    :param file_type: File extension of the document (e.g. ".pdf", ".docx").
    :return: Grounded answer generated from retrieved company document chunks.
    """
    vector_store = get_vector_store(document_bytes, file_type)
    retriever = get_retriever(vector_store)
    llm = init_llm()

    prompt = ChatPromptTemplate.from_template(
        """You are a helpful assistant answering questions strictly from internal company documents.
Use only the context below to answer the question accurately and concisely.
If the context does not contain enough information, respond with "I don't know based on the provided company documents."

Context:
{context}

Question: {question}
Answer:"""
    )

    def format_docs(docs) -> str:
        """Join retrieved document contents into a single context string."""
        return "\n\n".join(doc.page_content for doc in docs)

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain.invoke(user_query)
