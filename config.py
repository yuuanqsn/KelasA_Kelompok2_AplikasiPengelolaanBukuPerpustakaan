import os
from pathlib import Path

from dotenv import load_dotenv

# Muat kredensial dari file .env di folder proyek. Environment variable yang
# sudah diset di sistem tetap diutamakan (override=False).
load_dotenv(Path(__file__).resolve().parent / ".env")

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "db_perpustakaan")
DB_PORT = int(os.getenv("DB_PORT", "3307"))
