import argparse
from src.vector_store import HindiVectorStore
from src.answering import generate_answer
from src.config import TOP_K

def main():
    parser = argparse.ArgumentParser(description="Hindi/English RAG over Kalam's Hindi PDF")
    parser.add_argument("--question", "-q", help="Ask a question in Hindi or English")
    parser.add_argument("--top-k", type=int, default=TOP_K, help="Number of chunks to retrieve")
    args = parser.parse_args()

    question = args.question or input("अपना प्रश्न लिखें / Enter your question: ").strip()
    if not question:
        print("Please enter a question.")
        return

    store = HindiVectorStore()
    matches = store.search(question, top_k=args.top_k)
    answer = generate_answer(question, matches)

    print("\n" + "=" * 72)
    print("QUESTION:", question)
    print("\nANSWER:\n", answer)
    print("\nSOURCES:")
    for item in matches:
        print(
            f"- PDF page: {item['page']} | section: {item['section']} | "
            f"chunk_id: {item['chunk_id']} | similarity: {item['similarity']:.4f}"
        )
    print("=" * 72)

if __name__ == "__main__":
    main()
