"""
Optimized way of chunking
"""

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    CharacterTextSplitter,
    TokenTextSplitter,
    MarkdownHeaderTextSplitter,
    Language,
)
from langchain_community.document_loaders import PyPDFLoader
from dotenv import load_dotenv

load_dotenv()
