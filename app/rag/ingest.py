from pathlib import Path
from io import BytesIO
from pypdf import PdfReader
from docx import Document

from langchain_groq import ChatGroq
from langchain_core.runnables import RunnablePassthrough
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.vectorstores import VectorStoreRetriever
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

def init_llm() -> ChatGroq:
    """
    Initialize and return the Groq chat language model.

    :return: Configured ChatGroq instance.
    """
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.5)

    return llm

def parse_documents(document_bytes: bytes, file_type: str) -> str:
    """
    Parse documents based on their file type.

    :param document_bytes: Bytes of the document.
    :param file_type: Type of the document.
    :return: Text extracted from the document.
    """

    text = ""

    if (file_type == ".pdf"):
        doc = PdfReader(BytesIO(document_bytes))

        for page in doc.pages:
            text += (page.extract_text() or "") + "\n"

    elif (file_type == ".docx"):
        doc = Document(BytesIO(document_bytes))

        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text += paragraph.text.strip() + "\n"

    return text

def split_text(text: str) -> list[str]:
    """
    Split text into chunks.

    :param text: Text to split.
    :return: List of chunks.
    """


    splitter = RecursiveCharacterTextSplitter(chunk_size= 500, chunk_overlap= 50, separators= ["\n\n","\n", " ", ""])

    chunks = splitter.split_text(text)

    return chunks

def get_vector_store(document_bytes: bytes, file_type: str) -> Chroma:
    """
    Parse, chunk, embed, and persist document bytes into a Chroma vector store.

    :param document_bytes: Raw bytes of the uploaded document.
    :param file_type: File extension of the document (e.g. ".pdf", ".docx").
    :return: Persisted Chroma vector store containing the embedded chunks.
    """

    text = parse_documents(document_bytes, file_type)

    text_chunks = split_text(text)

    embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    vector_store = Chroma.from_texts(
        texts= text_chunks,
        embedding= embedding_model,
        persist_directory=str(Path(__file__).parent / "chroma_db"), 
    )

    return vector_store

def get_retriever(vector_store: Chroma) -> VectorStoreRetriever:
    """
    Create a similarity retriever from the given Chroma vector store.

    :param vector_store: Chroma vector store to build the retriever from.
    :return: Similarity-search retriever configured with k=3.
    """

    retriever = vector_store.as_retriever(
        search_type="similarity", search_kwargs={"k": 3}
    )
    
    return retriever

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

    response = rag_chain.invoke(user_query)

    return response
    


