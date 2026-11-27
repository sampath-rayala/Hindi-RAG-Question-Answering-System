from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
DATABASE_DIR = ROOT_DIR / "database"
PDF_PATH = DATA_DIR / "Agni_Ki_Udaan_Adhyayan_Sahayika_Hindi.pdf"

# Multilingual E5 supports Hindi passages and English-to-Hindi retrieval.
EMBEDDING_MODEL = "intfloat/multilingual-e5-small"
COLLECTION_NAME = "kalam_hindi_rag"
CHUNK_SIZE = 1200       # characters; a practical starting point for this short document
CHUNK_OVERLAP = 180     # characters retained between adjacent chunks
TOP_K = 4
