from io import BytesIO
from pypdf import PdfReader
from docx import Document

def parse_documents(document_bytes: bytes, file_type: str) -> str:
    """
    Parse documents based on their file type.

    :param document_bytes: Bytes of the document.
    :param file_type: Type of the document.
    :return: Text extracted from the document.
    """
    text = ""

    if file_type == ".pdf":
        doc = PdfReader(BytesIO(document_bytes))

        for page in doc.pages:
            text += (page.extract_text() or "") + "\n"

    elif file_type == ".docx":
        doc = Document(BytesIO(document_bytes))

        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text += paragraph.text.strip() + "\n"

    return text
