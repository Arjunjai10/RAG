"""Vector store management using FAISS."""
import os
from typing import List, Tuple
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from .config import VECTOR_STORE_PATH, EMBEDDINGS_MODEL


class VectorStore:
    """Manage FAISS vector store for document embeddings."""
    
    def __init__(self, model_name: str = EMBEDDINGS_MODEL):
        self.embeddings = HuggingFaceEmbeddings(model_name=model_name)
        self.db = None
        self.load_or_create()
    
    def load_or_create(self):
        """Load existing vector store or create a new one."""
        if os.path.exists(VECTOR_STORE_PATH):
            try:
                self.db = FAISS.load_local(VECTOR_STORE_PATH, self.embeddings)
            except Exception as e:
                print(f"Could not load vector store: {e}. Creating new one.")
                self.db = None
        else:
            self.db = None
    
    def add_documents(self, texts: List[str], metadatas: List[dict] = None):
        """Add documents to vector store."""
        if not texts:
            return
        
        if self.db is None:
            self.db = FAISS.from_texts(texts, self.embeddings, metadatas=metadatas or [])
        else:
            self.db.add_texts(texts, metadatas=metadatas or [])
        
        self.save()
    
    def search(self, query: str, k: int = 3) -> List[Tuple[str, float]]:
        """Search for relevant documents."""
        if self.db is None:
            return []
        
        results = self.db.similarity_search_with_scores(query, k=k)
        return [(doc.page_content, score) for doc, score in results]
    
    def save(self):
        """Save vector store to disk."""
        if self.db is not None:
            self.db.save_local(VECTOR_STORE_PATH)
    
    def is_empty(self) -> bool:
        """Check if vector store is empty."""
        return self.db is None or self.db.index.ntotal == 0
