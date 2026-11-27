from src.pdf_extractor import extract_pages
from src.chunking import make_chunks
from src.vector_store import HindiVectorStore

def main():
    pages = extract_pages()
    chunks = make_chunks(pages)
    print(f"Extracted {len(pages)} PDF pages and created {len(chunks)} chunks.")
    store = HindiVectorStore()
    count = store.add_chunks(chunks)
    print(f"Successfully stored {count} chunks in ChromaDB.")
    print("Ingestion complete. Run: python app.py")

if __name__ == "__main__":
    main()
