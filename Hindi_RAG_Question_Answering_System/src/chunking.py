import re
from .config import CHUNK_SIZE, CHUNK_OVERLAP
from .text_cleaner import clean_text

HEADING_RE = re.compile(r"^\s*(\d{1,2}\s*[·.]\s*[^\n]{2,100})\s*$", re.MULTILINE)

def split_sentences(text: str):
    # Respect Hindi danda, double danda, and common English sentence endings.
    parts = re.split(r"(?<=[।!?])\s+|(?<=[.!?])\s+", text)
    return [p.strip() for p in parts if p.strip()]

def make_chunks(pages, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Create page-aware chunks; headings are carried into metadata and text."""
    chunks = []
    for page_item in pages:
        page_no = page_item["page"]
        text = clean_text(page_item["text"])
        if not text:
            continue

        current_section = "Unlabelled section"
        # Split into paragraph-like blocks; page metadata remains exact.
        blocks = [b.strip() for b in text.split("\n") if b.strip()]
        buffer = ""

        def save_buffer(value):
            value = value.strip()
            if value:
                chunks.append({
                    "text": f"Section: {current_section}\n{value}",
                    "page": page_no,
                    "section": current_section,
                    "chunk_id": f"page-{page_no}-chunk-{len(chunks)+1:04d}",
                })

        for block in blocks:
            if HEADING_RE.match(block):
                if buffer:
                    save_buffer(buffer)
                    buffer = ""
                current_section = block.strip()
                continue

            candidate = (buffer + " " + block).strip() if buffer else block
            if len(candidate) <= chunk_size:
                buffer = candidate
                continue

            if buffer:
                save_buffer(buffer)
                # Keep a small overlap from the previous buffer.
                carry = buffer[-overlap:] if overlap > 0 else ""
                buffer = (carry + " " + block).strip()
            else:
                buffer = block

            while len(buffer) > chunk_size:
                # Prefer a sentence boundary near the chunk limit.
                boundary = max(
                    buffer.rfind("।", 0, chunk_size),
                    buffer.rfind(".", 0, chunk_size),
                    buffer.rfind("?", 0, chunk_size),
                    buffer.rfind("!", 0, chunk_size),
                )
                cut = boundary + 1 if boundary > chunk_size * 0.55 else chunk_size
                piece = buffer[:cut].strip()
                save_buffer(piece)
                buffer = buffer[max(0, cut-overlap):].strip()

        if buffer:
            save_buffer(buffer)
    return chunks
