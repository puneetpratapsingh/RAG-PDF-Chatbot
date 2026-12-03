# RAG-Based PDF Chatbot Using Agentic AI

## Project Overview

This project is an AI-powered PDF chatbot built using Retrieval-Augmented Generation (RAG) and Agentic AI. It allows users to upload multiple PDF documents and ask questions based on their content.

The chatbot retrieves relevant information from uploaded documents and generates context-aware answers using a Large Language Model (LLM).

## Features

- Upload multiple PDF documents.
- Extract text from PDF files.
- Split documents into smaller text chunks.
- Generate embeddings using Google Gemini.
- Store document embeddings in an in-memory vector store.
- Retrieve relevant information using similarity search.
- Generate answers using the Groq LLM.
- Maintain chat history during the session.
- Clear chat history using the Clear Chat button.

## Technologies Used

- Python
- Streamlit
- LangChain
- Retrieval-Augmented Generation (RAG)
- Agentic AI
- Google Gemini Embeddings
- Groq LLM
- InMemoryVectorStore
- PyPDF

## How It Works

### 1. PDF Upload

Users can upload one or more PDF documents through the Streamlit file uploader.

### 2. Document Loading

The `PyPDFLoader` loads the uploaded PDF files and extracts their text.

### 3. Text Splitting

The `RecursiveCharacterTextSplitter` divides the extracted text into smaller chunks.

- Chunk size: 1000 characters
- Chunk overlap: 200 characters

This helps the chatbot retrieve relevant information more effectively.

### 4. Embedding Generation

Google Gemini embeddings convert the text chunks into numerical vectors that represent their semantic meaning.

### 5. Vector Storage

The `InMemoryVectorStore` stores the generated embeddings and document chunks in memory.

### 6. Information Retrieval

When a user asks a question, the retrieval tool performs a similarity search and retrieves the three most relevant document chunks.

### 7. Answer Generation

The retrieved information is passed to the Groq LLM through a LangChain agent. The agent generates an answer based on the available document context.

The chatbot is instructed to respond with "No relevant information found in the documents." when the answer is not available in the retrieved information.

## Project Structure

```text
rag-agentic-pdf-chatbot/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

Note: The `.env` file contains API keys and should not be uploaded to GitHub. Create your own `.env` file locally.

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd rag-agentic-pdf-chatbot
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .env
```

Activate it on Windows:

```bash
.env\Scripts\activate

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Keys

Create a `.env` file in the project directory and add your API keys:

```env
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder values with your actual API keys.

### Step 5: Run the Application

```bash
streamlit run app.py
```

The chatbot will open in your browser.

## Future Improvements

- Support additional document formats.
- Add persistent vector database storage.
- Improve retrieval accuracy.
- Add document citations and page references.
- Add voice-based question answering.

## Author

Puneet Pratap Singh

B.Tech Student | Artificial Intelligence & Data Science

## License

This project is intended for educational and learning purposes.