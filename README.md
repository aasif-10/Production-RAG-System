# Supabase PDF Storage

Small Python utility for uploading PDF files to, and downloading them from, a
Supabase Storage bucket.

## Requirements

- Python 3.10 or newer
- A Supabase project and a Storage bucket

## Setup

Run these commands from this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Set the Supabase project URL, API key, and bucket name in `.env`. Use an API key
with only the permissions needed by your bucket's storage policies.

## Usage

```python
from supabase_storage import download_pdf, upload_pdf

storage_path = upload_pdf("documents/report.pdf")
download_pdf(storage_path, "downloads/report.pdf")
```

`upload_pdf` accepts files with a `.pdf` extension and uploads them using their
filename as the storage path. `download_pdf` writes the downloaded file to the
requested local path, creating its parent directory if needed.