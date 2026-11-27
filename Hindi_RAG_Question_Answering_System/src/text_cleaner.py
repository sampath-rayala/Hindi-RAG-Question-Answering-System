import re
import unicodedata

def clean_text(text: str) -> str:
    """Normalize Unicode (NFC) and clean PDF extraction artifacts conservatively."""
    text = unicodedata.normalize("NFC", text or "")
    text = text.replace("\u00ad", "")  # soft hyphen
    text = text.replace("\r", "\n")
    # Join line-break hyphenation in English words only; retain Hindi punctuation.
    text = re.sub(r"([A-Za-z])-\n([A-Za-z])", r"\1\2", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()
