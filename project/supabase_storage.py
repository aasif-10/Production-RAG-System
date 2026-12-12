import os
from pathlib import Path

from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_API_KEY = os.getenv("SUPABASE_API_KEY")
BUCKET = os.getenv("SUPABASE_BUCKET")

supabase = create_client(SUPABASE_URL, SUPABASE_API_KEY)


def upload_pdf(file_path: str):
    file_path = Path(file_path)

    if file_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF are allowed")

    storage_path = file_path.name

    with open(file_path, "rb") as file:
        result = supabase.storage.from_(BUCKET).upload(
            path=storage_path,
            file=file,
            file_options={"content-type": " application/pdf", "upsert": "false"},
        )

    return storage_path


def download_pdf(storage_path: str, output_path: str):
    response = supabase.storage.from_(BUCKET).download(storage_path)

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "wb") as file:
        file.write(response)

    return output_path
