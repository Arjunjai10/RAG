"""Document loading and chunking utilities."""
import os
from pathlib import Path
from typing import List, Tuple
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from .config import CHUNK_SIZE, CHUNK_OVERLAP, DOCUMENTS_DIR, SUPPORTED_EXTENSIONS


class DocumentLoader:
    """Load and process documents from various formats."""
    
    def __init__(self, chunk_size: int = CHUNK_SIZE, chunk_overlap: int = CHUNK_OVERLAP):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            separators=["\n\n", "\n", " ", ""]
        )
    
    def load_pdf(self, file_path: str) -> str:
        """Load text from PDF file."""
        text = ""
        with open(file_path, 'rb') as file:
            pdf_reader = PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text()
        return text
    
    def load_text_file(self, file_path: str) -> str:
        """Load text from TXT or MD file."""
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
        return text
    
    def load_document(self, file_path: str) -> Tuple[str, str]:
        """Load document based on file type."""
        file_ext = Path(file_path).suffix.lower()
        
        if file_ext == ".pdf":
            text = self.load_pdf(file_path)
        elif file_ext in {".txt", ".md"}:
            text = self.load_text_file(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_ext}")
        
        return text, file_ext
    
    def chunk_text(self, text: str) -> List[str]:
        """Split text into chunks."""
        chunks = self.text_splitter.split_text(text)
        return chunks
    
    def load_all_documents(self, docs_dir: str = None) -> List[Tuple[str, str]]:
        """Load all supported documents from directory."""
        if docs_dir is None:
            docs_dir = str(DOCUMENTS_DIR)
        
        documents = []
        docs_path = Path(docs_dir)
        
        if not docs_path.exists():
            return documents
        
        for file_path in docs_path.iterdir():
            if file_path.suffix.lower() in SUPPORTED_EXTENSIONS:
                try:
                    text, file_type = self.load_document(str(file_path))
                    documents.append((text, file_path.name))
                except Exception as e:
                    print(f"Error loading {file_path.name}: {e}")
        
        return documents
