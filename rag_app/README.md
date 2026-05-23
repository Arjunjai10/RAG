# Custom RAG Application with Streamlit

A modern Retrieval-Augmented Generation (RAG) application built with Streamlit, LangChain, and Ollama.

## 🎯 Features

- **Document Processing**: Supports PDF, TXT, and Markdown files
- **Vector Storage**: FAISS for efficient similarity search
- **Local LLM**: Ollama integration for offline AI
- **Web Interface**: Beautiful Streamlit UI for easy interaction
- **Context Retrieval**: Retrieves relevant documents before generating answers
- **Streaming Responses**: Real-time response generation

## 📋 Prerequisites

- Python 3.8+
- Ollama (https://ollama.ai)
- pip or conda

## 🚀 Quick Start

### 1. Install Dependencies

**Windows:**
```bash
setup.bat
```

**macOS/Linux:**
```bash
bash setup.sh
```

Or manually:
```bash
pip install -r requirements.txt
```

### 2. Setup Ollama

1. Install Ollama from https://ollama.ai
2. Run Ollama server:
   ```bash
   ollama serve
   ```
3. In another terminal, pull a model:
   ```bash
   ollama pull mistral
   ```

### 3. Prepare Your Documents

Place your documents in the `data/documents/` folder:
```
data/documents/
├── document1.pdf
├── document2.txt
└── notes.md
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open at `http://localhost:8501`

## 📁 Project Structure

```
rag_app/
├── app.py                   # Main Streamlit application
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── setup.bat               # Windows setup script
├── setup.sh                # Unix setup script
├── data/
│   ├── documents/          # Your documents folder
│   └── vectorstore/        # FAISS index storage
├── src/
│   └── rag/
│       ├── config.py       # Configuration settings
│       ├── document_loader.py  # Document processing
│       ├── vector_store.py     # FAISS vector store
│       └── rag_pipeline.py     # RAG orchestration
└── api/
    └── app.py              # REST API (optional)
```

## 🔧 Configuration

Edit `.env` file to customize:

```env
OLLAMA_MODEL=mistral              # LLM model
OLLAMA_BASE_URL=http://localhost:11434  # Ollama server
EMBEDDINGS_MODEL=sentence-transformers/all-MiniLM-L6-v2
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
TOP_K_RESULTS=3
```

## 💡 Usage Guide

1. **Initialize**: Click "Initialize RAG Pipeline" in the sidebar
2. **Process**: Click "Process Documents" to load your documents
3. **Query**: Enter your question and click "Search & Generate"
4. **Review**: Check retrieved context and AI-generated answers

## 🎓 How RAG Works

1. **Retrieval**: Your question is converted to embeddings and matched against document chunks
2. **Context**: Top-K relevant documents are retrieved
3. **Generation**: The LLM generates an answer using the retrieved context and question

## 🛠️ Troubleshooting

### Ollama Connection Error
- Ensure Ollama is running: `ollama serve`
- Check OLLAMA_BASE_URL in `.env`

### No Documents Found
- Place documents in `data/documents/`
- Supported formats: `.pdf`, `.txt`, `.md`
- Click "Process Documents" button

### Slow Response
- Try with fewer TOP_K_RESULTS
- Reduce CHUNK_SIZE
- Use a smaller Ollama model

## 📚 Supported Document Formats

- **PDF** (.pdf) - via PyPDF2
- **Text** (.txt) - plain text
- **Markdown** (.md) - markdown files

## 🔐 API (Optional)

To use the REST API instead:

```bash
python api/app.py
```

Then access:
- `POST /api/query` - Submit a query
- `POST /api/documents/process` - Process documents
- `GET /api/health` - Health check

## 📦 Dependencies

- **streamlit** - Web framework
- **langchain** - LLM orchestration
- **ollama** - Local LLM integration
- **faiss-cpu** - Vector similarity search
- **sentence-transformers** - Embeddings
- **PyPDF2** - PDF parsing

## 🎨 Customization

### Custom Prompt Template

Edit the prompt in `src/rag/rag_pipeline.py`:

```python
self.prompt_template = PromptTemplate(
    input_variables=["context", "question"],
    template="Your custom template here..."
)
```

### Styling

Modify CSS in `app.py` to change colors and layout.

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues and pull requests.

## ❓ FAQ

**Q: Can I use a different LLM?**
A: Yes, change `OLLAMA_MODEL` in `.env` to any available Ollama model.

**Q: How do I improve search results?**
A: Try adjusting `CHUNK_SIZE`, `CHUNK_OVERLAP`, and `TOP_K_RESULTS` in config.py.

**Q: Can this run on GPU?**
A: Yes! Install `faiss-gpu` instead of `faiss-cpu` for faster searches.

---

**Happy querying! 🚀**
