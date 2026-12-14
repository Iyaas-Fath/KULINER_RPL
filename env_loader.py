import os
from pathlib import Path

ENV_FILE = Path(__file__).resolve().parent / ".env"


def load_dotenv() -> None:
    """Isi os.environ dari .env; nilai di .env menang untuk model AI dan variabel yang kosong."""
    if not ENV_FILE.exists():
        return
    try:
        with ENV_FILE.open(encoding="utf-8") as env_file: 
            for raw_line in env_file:
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                if key and (key in ("GROQ_MODEL", "GEMINI_MODEL") or not os.environ.get(key, "").strip()):
                    os.environ[key] = value
    except OSError:
        pass
