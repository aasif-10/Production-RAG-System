from langchain_community.document_loaders import PyPDFLoader

from ..config import DATA_DIR


def load_pdf_file():
    loader = PyPDFLoader(str(DATA_DIR / "sample.pdf"))
    documents = loader.load()

    for i, doc in enumerate(documents):
        print(f"\n\nDocument {i+1}\n\n")
        print(f"content: {doc.page_content}")
        print("\n\n")
        print(f"metadata: {doc.metadata['source']}")


if __name__ == "__main__":
    load_pdf_file()
