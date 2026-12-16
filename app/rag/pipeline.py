from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from app.clients.llm import init_llm
from app.rag.retriever import get_retriever
from app.rag.vector_store import get_vector_store


def format_docs(docs: list[Document]) -> str:
    """Join retrieved document contents and source metadata into a context string."""
    sections = []
    for doc in docs:
        meta = doc.metadata
        source = (
            f"document_id={meta.get('document_id')}, "
            f"file_name={meta.get('file_name')}, "
            f"page_number={meta.get('page_number', 'N/A')}"
        )
        sections.append(f"[{source}]\n{doc.page_content}")

    return "\n\n".join(sections)


def rag_pipeline(
    user_query: str,
    document_id: str,
    namespace: str,
) -> str:
    """
    Retrieve relevant company document chunks from Pinecone and answer a user query.

    :param user_query: Question to answer from the indexed document.
    :param document_id: Unique identifier of the document to filter retrieval by.
    :param namespace: Pinecone namespace to query.
    :return: Grounded answer generated from retrieved company document chunks.
    """
    vector_store = get_vector_store(namespace)
    retriever = get_retriever(vector_store, document_id)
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

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain.invoke(user_query)
