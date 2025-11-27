import os
from pathlib import Path


class AppSettings:
    """Application-level configuration (non-LLM)."""

    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    DATA_PATH = Path(
        os.getenv(
            "DATA_PATH",
            os.path.expanduser("~/Downloads/indian_food/cuisines.csv"),
        )
    )
    DB_PATH = Path(os.getenv("DB_PATH", BASE_DIR / "chroma_db"))


settings = AppSettings()