import os
from dotenv import load_dotenv

load_dotenv()

def generate_answer(query, matches):
    """Use an optional LLM; otherwise return a transparent extractive response."""
    if not matches:
        return "मुझे दिए गए दस्तावेज़ में इस प्रश्न का उत्तर नहीं मिला।"

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if api_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            context = "\n\n".join(
                f"[Page {m['page']} | {m['section']} | {m['chunk_id']}]\n{m['text']}"
                for m in matches
            )
            response = client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                temperature=0,
                messages=[
                    {"role": "system", "content":
                     "Answer only from the supplied document context. "
                     "If the answer is not present, say that the document does not provide it. "
                     "Do not use outside knowledge. Answer in the language of the question."},
                    {"role": "user", "content": f"Question: {query}\n\nContext:\n{context}"},
                ],
            )
            return response.choices[0].message.content.strip()
        except Exception as exc:
            print(f"Optional LLM unavailable; using extractive mode. Details: {exc}")

    # This fallback deliberately shows retrieved evidence rather than inventing a summary.
    return "दस्तावेज़ से प्राप्त संबंधित अंश:\n" + "\n".join(
        f"- {m['text']}" for m in matches[:2]
    )
