from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma

load_dotenv()

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def create_vector_store():
    # load the pdf
    loader = PyPDFLoader("sample.pdf")
    documents = loader.load()

    # chunk the documents
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    chunks = splitter.split_documents(documents)

    # embeddings + store in vectordb
    vector_store = Chroma.from_documents(
        documents=chunks, embedding=embedding_model, persist_directory="./chroma_db"
    )

    return vector_store


vector_store = create_vector_store()


def basic_rag():
    retriever = vector_store.as_retriever(
        search_type="similarity", search_kwargs={"k": 2}
    )
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.5)

    # RAG Prompt Template
    prompt = ChatPromptTemplate.from_template("""
        You are a helpful assistant that answers questions based on the context provided.
        Context: {context}
        Question: {question}
        Answer:

        Make sure to provide a detailed and accurate answer based on the context. If the context does not contain enough information, respond with "I don't know."
        """)

    # format retrieved documents
    def format_docs(docs):
        return "\n\n".join([doc.page_content for doc in docs])

    # RAG chain
    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    question = "What are the four evaluation metrics mentioned for classification tasks, and what do they measure?"
    response = rag_chain.invoke(question)
    print(f"Question: {question}\n")
    print(f"Answer: {response}\n")


basic_rag()
