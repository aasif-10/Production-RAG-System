from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )

    pinecone_api_key: str
    pinecone_index_host: str
    pinecone_cloud: str
    pinecone_region: str
    pinecone_ready_timeout: int

    supabase_project_url: str
    supabase_api_key: str
    supabase_bucket_name: str

    database_url: str

    rius_api_key: str
    rius_service_name: str
    rius_disabled: bool
    rius_capture_content: bool


@lru_cache
def get_settings() -> Settings:
    return Settings()
