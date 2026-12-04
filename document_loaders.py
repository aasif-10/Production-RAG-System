from langchain_community.document_loaders import PyPDFLoader
from dotenv import load_dotenv

load_dotenv()


def load_pdf_file():
    loader = PyPDFLoader("sample.pdf")

    documents = loader.load()

    for i, doc in enumerate(documents):
        print(f"\n\nDocument {i+1}\n\n")
        print(f"content: {doc.page_content}")
        print("\n\n")
        print(f"metadata: {doc.metadata["source"]}")


load_pdf_file()
