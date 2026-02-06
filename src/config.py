
import os

DEFAULT_SQLITE_URL = "sqlite+pysqlite:///:memory:"
DATABASE_URL = os.getenv("DATABASE_URL", DEFAULT_SQLITE_URL)
