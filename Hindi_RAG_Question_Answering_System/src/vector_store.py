import chromadb
from sentence_transformers import SentenceTransformer
from .config import DATABASE_DIR, EMBEDDING_MODEL, COLLECTION_NAME

class HindiVectorStore:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)
        client = chromadb.PersistentClient(path=str(DATABASE_DIR))
        self.collection = client.get_or_create_collection(
            name=COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"},
        )

    def embed_passages(self, texts):
        # E5 models expect a task prefix for passages.
        return self.model.encode(
            [f"passage: {text}" for text in texts],
            normalize_embeddings=True,
            show_progress_bar=True,
        ).tolist()

    def embed_query(self, query):
        return self.model.encode(
            [f"query: {query}"],
            normalize_embeddings=True,
        ).tolist()[0]

    def add_chunks(self, chunks):
        if not chunks:
            raise ValueError("No text chunks were extracted from the PDF.")
        ids = [c["chunk_id"] for c in chunks]
        documents = [c["text"] for c in chunks]
        metadatas = [{"page": int(c["page"]), "section": c["section"]} for c in chunks]
        embeddings = self.embed_passages(documents)

        # Upsert makes ingestion safe to repeat without duplicate IDs.
        self.collection.upsert(
            ids=ids, documents=documents, metadatas=metadatas, embeddings=embeddings
        )
        return len(chunks)

    def search(self, query, top_k=4):
        if self.collection.count() == 0:
            raise RuntimeError("The vector database is empty. Run: python ingest.py")
        result = self.collection.query(
            query_embeddings=[self.embed_query(query)],
            n_results=min(top_k, self.collection.count()),
            include=["documents", "metadatas", "distances"],
        )
        matches = []
        for doc, metadata, distance, chunk_id in zip(
            result["documents"][0],
            result["metadatas"][0],
            result["distances"][0],
            result["ids"][0],
        ):
            matches.append({
                "text": doc,
                "page": metadata["page"],
                "section": metadata["section"],
                "chunk_id": chunk_id,
                "distance": float(distance),
                "similarity": 1.0 - float(distance),
            })
        return matches
