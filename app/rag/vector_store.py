from pathlib import Path

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from app.rag.chunker import split_text
from app.rag.parser import parse_documents


def get_vector_store(document_bytes: bytes, file_type: str) -> Chroma:
    """
    Parse, chunk, embed, and persist document bytes into a Chroma vector store.

    :param document_bytes: Raw bytes of the uploaded document.
    :param file_type: File extension of the document (e.g. ".pdf", ".docx").
    :return: Persisted Chroma vector store containing the embedded chunks.
    """
    text = parse_documents(document_bytes, file_type)
    text_chunks = split_text(text)

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return Chroma.from_texts(
        texts=text_chunks,
        embedding=embedding_model,
        persist_directory=str(Path(__file__).parent / "chroma_db"),
    )
