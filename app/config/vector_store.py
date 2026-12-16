from pinecone import Pinecone
from app.core.settings import get_settings

settings = get_settings()

pc = Pinecone(api_key=settings.pinecone_api_key)

index = pc.Index(host=settings.pinecone_index_host)

