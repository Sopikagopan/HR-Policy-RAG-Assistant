# HR Policy and Employee Handbook Assistant

An AI-powered **Retrieval-Augmented Generation (RAG)** application that helps employees quickly find accurate information from HR policy documents and employee handbooks.

The application uses **LangChain, Groq LLM, Hugging Face embeddings, and ChromaDB** to retrieve relevant information from HR documents and generate context-based answers. It provides a user-friendly chat interface using Streamlit and a REST API using FastAPI.

## Project Overview

Understanding HR policies can be time-consuming, especially when employees need to search through lengthy employee handbooks.

This project solves that problem by allowing users to ask questions in natural language and receive answers based on the content of the uploaded HR policy document.

Instead of manually searching through a PDF, employees can interact with an AI-powered assistant to retrieve relevant policy information.

## Key Features

- **PDF Document Loading:** Extracts text from HR policy PDF documents.
- **Text Cleaning:** Cleans and prepares extracted document content.
- **Text Chunking:** Splits large documents into smaller chunks for efficient retrieval.
- **Text Embeddings:** Converts document chunks into numerical vector representations using Hugging Face embeddings.
- **Vector Database:** Stores and manages document embeddings using ChromaDB.
- **Semantic Search:** Retrieves relevant document sections based on the user's question.
- **AI-Powered Responses:** Uses Groq LLM to generate answers grounded in retrieved HR policy content.
- **Conversational Memory:** Maintains conversation history to understand follow-up questions.
- **FastAPI Backend:** Provides REST API endpoints for interacting with the RAG pipeline.
- **Streamlit Frontend:** Provides an interactive chat interface for users.
- **Source References:** Displays relevant source document information, including page details.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM Framework | LangChain |
| Large Language Model | Groq – `openai/gpt-oss-20b` |
| Embedding Model | `sentence-transformers/all-MiniLM-L6-v2` |
| Vector Database | ChromaDB |
| Document Loader | PyPDF / PyPDFLoader |
| Text Splitting | RecursiveCharacterTextSplitter |
| Backend | FastAPI |
| Frontend | Streamlit |
| API Server | Uvicorn |
| Environment Management | Python Virtual Environment |
| Configuration | Python-dotenv |

## System Architecture

The application follows a Retrieval-Augmented Generation (RAG) architecture.

### 1. Document Ingestion

- Loads the HR policy PDF document.
- Extracts text from the document.
- Cleans the extracted text.
- Splits the document into smaller chunks.

### 2. Embedding Generation

- Converts text chunks into vector embeddings.
- Uses the Hugging Face `all-MiniLM-L6-v2` embedding model.
- Stores the generated embeddings in ChromaDB.

### 3. Information Retrieval

- Accepts a user's question.
- Converts the question into an embedding.
- Performs similarity search in ChromaDB.
- Retrieves the most relevant document chunks.

### 4. Response Generation

- Sends the retrieved context and user's question to the Groq LLM.
- Generates an answer based on the retrieved HR policy information.
- Uses conversation history to understand follow-up questions.
- Includes source information in the response.

### 5. Application Interface

- FastAPI handles backend requests.
- Streamlit provides the interactive chat interface.
- Users can ask HR-related questions and view answers with source references.

## Project Structure

```text
HR policies Handbook -RAG/
│
├── data/
│   └── documents/
│       └── hr_policy.pdf
│
├── document_loaders/
│   ├── __init__.py
│   └── pdf_loader.py
│
├── text_processing/
│   ├── __init__.py
│   └── text_cleaning.py
│
├── text_splitters/
│   ├── __init__.py
│   └── recursive_splitter.py
│
├── embeddings/
│   ├── __init__.py
│   └── embedding_model.py
│
├── vector_database/
│   ├── __init__.py
│   └── chroma_db.py
│
├── retrievers/
│   ├── __init__.py
│   └── similarity_search.py
│
├── prompts/
│   └── rag_prompt.py
│
├── llm/
│   ├── __init__.py
│   ├── gemini_model.py
│   └── groq_model.py
│
├── rag_pipeline/
│   ├── __init__.py
│   ├── indexing.py
│   ├── retrieval.py
│   └── generation.py
│
├── memory/
│   ├── __init__.py
│   └── chat_memory.py
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
│
├── frontend/
│   └── streamlit_app.py
│
├── test_cleaning.py
├── requirements.txt
├── screenshots/
│   ├── chatbot_interface.png
│   ├── chatbot_response.png
│   └── fastapi_docs.png
│
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/Sopikagopan/HR-Policy-RAG-Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd HR-Policy-RAG-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv RAG_env
```

### 4. Activate the Environment

For Windows:

```bash
RAG_env\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 7. Add the HR Policy Document

Place your HR policy PDF inside:

```text
data/documents/hr_policy.pdf
```

The original HR handbook is not included in this public repository. Use a document you are authorized to process.

## Running the Application

### Step 1: Build the Vector Database

Run the indexing pipeline to load the PDF, process the text, generate embeddings, and store the chunks in ChromaDB.

```bash
python -m rag_pipeline.indexing
```

Run this step when setting up the project or whenever you need to rebuild the vector database.

### Step 2: Start the FastAPI Backend

Open a terminal in the project root and run:

```bash
uvicorn backend.main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### Step 3: Start the Streamlit Frontend

Open another terminal, activate the environment, and run:

```bash
streamlit run frontend/streamlit_app.py
```

The Streamlit application will open in your browser.

## Example Questions

Users can ask questions such as:

- What is the annual leave policy?
- What is Leave Without Pay (LWP)?
- Who is eligible for compensatory off?
- Can I carry forward my annual leave?
- What is the procedure for applying for leave?

The assistant retrieves relevant information from the HR handbook and generates answers based on the retrieved content.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Checks backend health |
| POST | `/chat` | Sends a question to the RAG assistant |

### Example Chat Request

```json
{
  "question": "What is the annual leave policy?",
  "session_id": "user_001"
}
```

## Key Project Outcomes

- Successfully processed a 34-page HR policy handbook.
- Generated 106 text chunks using recursive text splitting.
- Generated 384-dimensional embeddings using `all-MiniLM-L6-v2`.
- Successfully stored 106 chunks in ChromaDB.
- Implemented semantic retrieval and context-based answer generation.
- Integrated Groq LLM for response generation.
- Implemented conversational memory for follow-up questions.
- Successfully integrated FastAPI and Streamlit.

## Future Enhancements

- Support for multiple HR policy documents.
- Improved retrieval evaluation and answer quality evaluation.
- Persistent conversational memory.
- User authentication and role-based access.
- Deployment to a cloud platform.
- Improved document management and administrative interface.

## Learning Outcomes

Through this project, I gained practical experience in:

- Retrieval-Augmented Generation (RAG).
- LangChain and LLM integration.
- Document processing and text chunking.
- Vector embeddings and semantic search.
- ChromaDB vector storage.
- Prompt engineering and conversational memory.
- REST API development using FastAPI.
- Interactive application development using Streamlit.

## Author

**Sopikagopan**

GitHub: https://github.com/Sopikagopan

---

*This project was developed as a practical implementation of Retrieval-Augmented Generation for HR policy information retrieval and question answering.*