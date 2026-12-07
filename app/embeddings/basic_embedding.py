from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from ..config import CHROMA_DIR, DATA_DIR


def load_chunks():
    loader = PyPDFLoader(str(DATA_DIR / "sample.pdf"))
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    return splitter.split_documents(documents)


def create_vector_store():
    chunks = load_chunks()
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    return Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=str(CHROMA_DIR),
    )


def build_rag_chain(vector_store):
    retriever = vector_store.as_retriever(
        search_type="similarity", search_kwargs={"k": 2}
    )
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.5)

    prompt = ChatPromptTemplate.from_template("""
        You are a helpful assistant that answers questions based on the context provided.
        Context: {context}
        Question: {question}
        Answer:

        Make sure to provide a detailed and accurate answer based on the context. If the context does not contain enough information, respond with "I don't know."
        """)

    def format_docs(docs):
        return "\n\n".join([doc.page_content for doc in docs])

    return (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )


def basic_embedding():
    vector_store = create_vector_store()
    rag_chain = build_rag_chain(vector_store)

    question = "What are the four evaluation metrics mentioned for classification tasks, and what do they measure?"
    response = rag_chain.invoke(question)
    print(f"Question: {question}\n")
    print(f"Answer: {response}\n")


if __name__ == "__main__":
    basic_embedding()
