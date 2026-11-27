import fitz
from .config import PDF_PATH

def extract_pages(pdf_path=PDF_PATH):
    """Extract text page-by-page so the original PDF page number is preserved."""
    pdf_path = str(pdf_path)
    pages = []
    with fitz.open(pdf_path) as doc:
        for index, page in enumerate(doc):
            text = page.get_text("text", sort=True)
            pages.append({
                "page": index + 1,
                "text": text,
            })
    return pages
