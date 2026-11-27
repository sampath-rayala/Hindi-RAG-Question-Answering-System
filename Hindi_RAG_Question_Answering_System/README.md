# Hindi RAG Question Answering System

A beginner-friendly Retrieval-Augmented Generation (RAG) project built for the MegaMindz AI Solutions Level 1 assignment. It indexes the supplied Hindi PDF about A.P.J. Abdul Kalam and retrieves evidence for questions asked in Hindi or English.

## Architecture

`Hindi PDF → PyMuPDF extraction → Unicode NFC cleaning → page/section-aware chunking → multilingual E5 embeddings → ChromaDB → top-k retrieval → grounded answer + citations`

## Technology choices

- **Python:** straightforward ecosystem for document processing and ML.
- **PyMuPDF:** extracts text page-by-page and preserves PDF page numbers.
- **Unicode NFC:** normalizes Devanagari text without transliterating it.
- **Hindi danda-aware chunking:** recognizes `।`, `?`, `!`, and English sentence endings; stores page, section, and chunk ID as metadata.
- **intfloat/multilingual-e5-small:** a multilingual embedding model intended for cross-lingual retrieval. The code adds the required `passage:` and `query:` prefixes.
- **ChromaDB:** local persistent vector database; no hosted database account is needed.
- **Answer generation:** optional OpenAI API if configured. Without an API key, the system returns the retrieved evidence passages instead of making up a generated answer.

## Chunking strategy

The initial settings are **1,200 characters per chunk** and **180 characters of overlap**. This is a practical starting point for a short, 22-page document. Paragraphs are combined until the chunk limit is reached; long blocks are split near Hindi danda or sentence punctuation. Overlap helps retain context at boundaries. These are tunable engineering choices, not fixed requirements from the assignment. Retrieval quality should be checked using the six required queries.

## Project structure

```text
Hindi_RAG_Question_Answering_System/
├── data/
│   ├── Agni_Ki_Udaan_Adhyayan_Sahayika_Hindi.pdf
│   └── Internship_Screening_Assignment_Level_1.pdf
├── database/                 # ChromaDB files created during ingestion
├── src/
│   ├── config.py
│   ├── pdf_extractor.py
│   ├── text_cleaner.py
│   ├── chunking.py
│   ├── vector_store.py
│   └── answering.py
├── app.py
├── ingest.py
├── test_queries.py
├── results.md
├── requirements.txt
└── README.md
```

## Run in VS Code (Windows)

Open this project folder in VS Code. Open Terminal → New Terminal and run:

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python ingest.py
```

The first ingestion downloads the multilingual embedding model, so an internet connection is needed once. The model is then cached locally. Ingestion creates the local ChromaDB database in `database/`.

Ask a question:

```powershell
python app.py
```

Or pass it directly:

```powershell
python app.py --question "कलाम को भारत रत्न किस वर्ष प्राप्त हुआ?"
python app.py --question "Which institution did Kalam attend to study aeronautical engineering?"
```

Run all six required tests:

```powershell
python test_queries.py
```

## Optional LLM answers

The project works without a paid API. By default it returns retrieved evidence passages (extractive fallback). To enable generated answers, copy `.env.example` to `.env`, add your own `OPENAI_API_KEY`, and optionally set `OPENAI_MODEL`. Never commit `.env` or API keys to GitHub. The prompt instructs the model to answer only from retrieved document context.

## Citation design

Every retrieved chunk stores:
- `page`: 1-based PDF page number
- `section`: detected section heading
- `chunk_id`: stable chunk identifier

The CLI prints these fields and the similarity value from the vector search. Citations are created from ChromaDB metadata at answer time, not typed into the application response.

## Evaluation and limitations

- `results.md` contains document-verified reference answers for the six required questions. It explicitly distinguishes those references from live retrieval scores.
- Run `python test_queries.py` to see actual top-k retrieved chunks and their metadata.
- The PDF is text-extracted with PyMuPDF. Complex multi-column layouts or tables may need a dedicated table extractor; the source's simple timeline and awards tables are expected to be mostly represented in extracted page text.
- Chunk size, overlap, and top-k should be tuned using retrieval evaluation. A future improvement is a small labelled set of expected source pages, followed by recall@k measurement.
- Another improvement is hybrid BM25 + vector search and a cross-encoder reranker.

## Important

The embedding model download and package installation require internet access. No API key is required for ingestion, vector search, or extractive answers. Be prepared to explain every module in an interview; this project is intentionally organized into small files for learning.
