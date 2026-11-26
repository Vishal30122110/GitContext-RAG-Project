import os
from dotenv import load_dotenv
load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


COLLECTION = "code"
DENSE_MODEL = "BAAI/bge-small-en-v1.5"
DENSE_DIM = 384
SPARSE_MODEL = "Qdrant/bm25"

REPOS_DIR = "data/repos"
MAX_FILE_BYTES = 200_000
MAX_LONG_FUNCTION_LINES = 300
TOP_K = 5
PREFETCH_K = 30

SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "dist", "build", "__pycache__", ".tox"}
SKIP_FILES = {"package-lock.json", "yarn.lock", "poetry.lock", "pnpm-lock.yaml"}
CODE_EXTS = {".py": "python", ".js": "javascript", ".ts": "typescript"}