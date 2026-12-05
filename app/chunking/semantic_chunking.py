from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_experimental.text_splitter import SemanticChunker
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from langchain_chroma import Chroma

from ..config import CHROMA_DIR, DATA_DIR


def semantic_chunking():
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.5)

    loader = PyPDFLoader(str(DATA_DIR / "sample.pdf"))
    documents = loader.load()

    splitter = SemanticChunker(
        embeddings=embedding_model,
        breakpoint_threshold_type="percentile",
        breakpoint_threshold_amount=95,
    )

    chunks = splitter.split_documents(documents)

    print("Total chunks:", len(chunks))

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=str(CHROMA_DIR),
    )

    vector_retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    bm25_retriever = BM25Retriever.from_documents(chunks, k=3)

    ensemble_retriever = EnsembleRetriever(
        retrievers=[bm25_retriever, vector_retriever], weights=[0.5, 0.5]
    )

    query = "Where is the Student Helpdesk located?"
    results = ensemble_retriever.invoke(query)
    context = "\n\n".join(doc.page_content for doc in results)

    response = llm.invoke(f"""Answer the question using only the context below.
If the answer is unavailable, say so.

Context:
{context}

Question: {query}
""")

    print("\nAnswer:")
    print(response.content)


if __name__ == "__main__":
    semantic_chunking()
