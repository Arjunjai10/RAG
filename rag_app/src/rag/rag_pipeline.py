"""RAG pipeline orchestration."""
from typing import List, Tuple
import google.generativeai as genai
from langchain.prompts import PromptTemplate
from .config import GOOGLE_API_KEY, GOOGLE_MODEL, TOP_K_RESULTS
from .document_loader import DocumentLoader
from .vector_store import VectorStore


class RAGPipeline:
    """Main RAG pipeline combining retrieval and generation."""
    
    def __init__(self):
        self.vector_store = VectorStore()
        self.document_loader = DocumentLoader()
        genai.configure(api_key=GOOGLE_API_KEY)
        self.model = genai.GenerativeModel(GOOGLE_MODEL)
        self.prompt_template = PromptTemplate(
            input_variables=["context", "question"],
            template="""Use the following context to answer the question. If you don't know the answer, say so.

Context:
{context}

Question: {question}

Answer:"""
        )
    
    def initialize_vector_store(self, docs_directory: str = None):
        """Initialize vector store with documents."""
        documents = self.document_loader.load_all_documents(docs_directory)
        
        for text, filename in documents:
            chunks = self.document_loader.chunk_text(text)
            metadatas = [{"source": filename} for _ in chunks]
            self.vector_store.add_documents(chunks, metadatas)
        
        return len(documents)
    
    def retrieve_context(self, query: str, k: int = TOP_K_RESULTS) -> Tuple[str, List]:
        """Retrieve relevant context from vector store."""
        results = self.vector_store.search(query, k=k)
        context = "\n\n".join([doc[0] for doc in results])
        return context, results
    
    def generate_response(self, query: str, context: str) -> str:
        """Generate response using Google's Generative AI."""
        prompt = self.prompt_template.format(context=context, question=query)
        response = self.model.generate_content(prompt)
        return response.text
    
    def query(self, question: str, k: int = TOP_K_RESULTS) -> Tuple[str, List]:
        """Full RAG query pipeline."""
        context, results = self.retrieve_context(question, k=k)
        response = self.generate_response(question, context)
        return response, results
    
    def is_initialized(self) -> bool:
        """Check if vector store is initialized."""
        return not self.vector_store.is_empty()
