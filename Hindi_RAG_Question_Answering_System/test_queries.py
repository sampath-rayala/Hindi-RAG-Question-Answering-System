from src.vector_store import HindiVectorStore
from src.answering import generate_answer

QUERIES = [
    "SLV-III ने किस उपग्रह को कक्षा में स्थापित किया और किस वर्ष?",
    "कलाम को भारत रत्न किस वर्ष प्राप्त हुआ?",
    "पोखरण-II में कलाम की क्या भूमिका थी?",
    "Which institution did Kalam attend to study aeronautical engineering?",
    "Who co-wrote the autobiography, and in what year was it published?",
    "How and where did Kalam die in 2015?",
]

def main():
    store = HindiVectorStore()
    for number, query in enumerate(QUERIES, start=1):
        matches = store.search(query, top_k=4)
        print(f"\n{'#' * 78}\nTEST {number}: {query}")
        print("ANSWER:")
        print(generate_answer(query, matches))
        print("CITATIONS:")
        for item in matches:
            print(
                f"page={item['page']} | section={item['section']} | "
                f"chunk_id={item['chunk_id']} | similarity={item['similarity']:.4f}"
            )

if __name__ == "__main__":
    main()
