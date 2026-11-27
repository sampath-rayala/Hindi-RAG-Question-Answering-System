# Hindi RAG Question Answering System

## 📌 Project Overview

The **Hindi RAG (Retrieval-Augmented Generation) Question Answering System** is an AI-powered application that allows users to ask questions about PDF documents in Hindi and receive relevant answers based on the document content.

The system extracts text from PDF files, divides it into smaller chunks, generates vector embeddings, and stores them in ChromaDB. When a user asks a question, the system retrieves relevant information and generates an appropriate answer using the RAG approach.

## 🎯 Objectives

- Build an AI-powered question-answering system for Hindi PDF documents.
- Extract and process text from PDF files.
- Retrieve relevant information using semantic search.
- Generate context-based answers.
- Reduce manual searching through lengthy PDF documents.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyMuPDF | PDF text extraction |
| ChromaDB | Vector database |
| Sentence Transformers | Text embeddings |
| PyTorch | Machine learning framework |
| NumPy | Numerical operations |
| OpenAI | AI-based answer generation |
| Python-dotenv | Environment variable management |

## 🏗️ Project Architecture

1. **PDF Upload:** Provide a Hindi PDF document.
2. **Text Extraction:** Extract text using PyMuPDF.
3. **Text Chunking:** Divide extracted text into smaller chunks.
4. **Embedding Generation:** Convert text chunks into vector embeddings.
5. **Vector Storage:** Store embeddings in ChromaDB.
6. **Question Processing:** Accept user questions.
7. **Semantic Search:** Retrieve relevant chunks from the vector database.
8. **Answer Generation:** Generate answers using the retrieved context.

## 📂 Project Structure

```text
Hindi_RAG_Question_Answering_System/
│
├── data/
│
├── database/
│
├── src/
│   ├── answering.py
│   ├── chunking.py
│   ├── config.py
│   ├── pdf_extractor.py
│   ├── text_cleaner.py
│   └── vector_store.py
│
├── .env.example
├── .gitignore
├── app.py
├── ingest.py
├── requirements.txt
├── results.md
└── test_queries.py
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sampath-rayala/Hindi-RAG-Question-Answering-System.git
```

### 2. Navigate to the Project Folder

```bash
cd Hindi-RAG-Question-Answering-System
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file using `.env.example` and configure the required API credentials.

Keep your API keys private. Never upload your `.env` file to GitHub.

## ▶️ How to Run

### Step 1: Process the PDF Document

Place your PDF document in the appropriate project data folder and run:

```bash
python ingest.py
```

### Step 2: Ask Questions

Run the application with a question:

```bash
python app.py --question "What is the main topic of this document?"
```

### Step 3: Customize Retrieval

You can specify the number of retrieved chunks using:

```bash
python app.py --question "Ask your question here" --top-k 5
```

## 💡 Key Features

- Hindi PDF document processing.
- Automatic text extraction.
- Intelligent text chunking.
- Semantic search using vector embeddings.
- Context-based question answering.
- Vector storage using ChromaDB.
- Command-line question interface.

## 📊 Project Results

In the tested document, the system successfully extracted 22 PDF pages and generated 31 text chunks, which were stored in ChromaDB.

## 🚀 Future Enhancements

- Develop a user-friendly web interface.
- Support multiple PDF document uploads.
- Add multilingual question answering.
- Improve answer accuracy and retrieval performance.
- Deploy the application as a web-based service.

## 👨‍💻 Author

**Sampath Kumar**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: https://github.com/sampath-rayala

---

⭐ If you find this project interesting, feel free to explore the repository!
