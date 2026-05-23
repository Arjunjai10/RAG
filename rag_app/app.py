"""Main Streamlit application for RAG system."""
import streamlit as st
import os
from pathlib import Path
from src.rag.rag_pipeline import RAGPipeline
from src.rag.config import DOCUMENTS_DIR

# Page configuration
st.set_page_config(
    page_title="Custom RAG Application",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stTitle {
        color: #1f77e4;
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .query-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .response-box {
        background-color: #e8f4f8;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77e4;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'rag_pipeline' not in st.session_state:
    st.session_state.rag_pipeline = None
    st.session_state.initialized = False
    st.session_state.error_message = None

def initialize_rag():
    """Initialize RAG pipeline."""
    try:
        with st.spinner("Initializing RAG pipeline..."):
            st.session_state.rag_pipeline = RAGPipeline()
            st.session_state.initialized = st.session_state.rag_pipeline.is_initialized()
            st.session_state.error_message = None
    except Exception as e:
        st.session_state.error_message = str(e)
        st.error(f"Error initializing RAG: {e}")

def process_documents():
    """Process documents from the documents directory."""
    try:
        if not st.session_state.rag_pipeline:
            initialize_rag()
        
        with st.spinner("Processing documents..."):
            doc_count = st.session_state.rag_pipeline.initialize_vector_store()
            st.session_state.initialized = True
            st.success(f"✅ Processed {doc_count} document(s)")
    except Exception as e:
        st.error(f"Error processing documents: {e}")

# Header
st.markdown("<h1 class='stTitle'>🤖 Custom RAG Application</h1>", unsafe_allow_html=True)
st.markdown("Ask questions about your documents using AI-powered retrieval and generation")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Status section
    st.subheader("System Status")
    if st.session_state.rag_pipeline is None:
        st.warning("RAG pipeline not initialized")
    elif st.session_state.initialized:
        st.success("✅ RAG pipeline initialized")
    else:
        st.info("ℹ️ No documents loaded")
    
    # Initialize button
    if st.button("🔄 Initialize RAG Pipeline", use_container_width=True):
        initialize_rag()
    
    # Document management
    st.subheader("📄 Document Management")
    
    # Show document count
    if DOCUMENTS_DIR.exists():
        doc_files = [f for f in DOCUMENTS_DIR.iterdir() if f.suffix.lower() in {'.pdf', '.txt', '.md'}]
        st.metric("Documents in folder", len(doc_files))
        
        if doc_files:
            with st.expander("View documents"):
                for doc in doc_files:
                    st.write(f"• {doc.name}")
    
    # Process documents button
    if st.button("📚 Process Documents", use_container_width=True):
        process_documents()
    
    # Configuration
    st.subheader("🔧 Configuration")
    st.write("LLM: `Google Gemini Pro`")
    st.write("Embeddings: `all-MiniLM-L6-v2`")
    st.write("Top Results: `3`")

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("💬 Ask a Question")
    
    if not st.session_state.initialized:
        st.info("""
        📋 **Getting Started:**
        1. Place your documents in the `data/documents/` folder
        2. Supported formats: PDF, TXT, MD
        3. Click "Process Documents" in the sidebar
        4. Start asking questions!
        """)
    
    # Query input
    query = st.text_area(
        "Enter your question:",
        placeholder="Ask me anything about your documents...",
        height=100,
        key="query_input"
    )
    
    col_search, col_clear = st.columns(2)
    
    with col_search:
        search_button = st.button("🔍 Search & Generate", use_container_width=True, type="primary")
    
    with col_clear:
        if st.button("🗑️ Clear", use_container_width=True):
            st.session_state.query_input = ""
            st.rerun()
    
    # Process query
    if search_button and query.strip():
        if not st.session_state.initialized:
            st.error("❌ Please initialize the RAG pipeline and process documents first!")
        else:
            try:
                with st.spinner("Searching and generating response..."):
                    response, results = st.session_state.rag_pipeline.query(query)
                    
                    # Display response
                    st.markdown("<div class='response-box'>", unsafe_allow_html=True)
                    st.subheader("🎯 Answer:")
                    st.write(response)
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                    # Display retrieved documents
                    st.subheader("📚 Retrieved Context:")
                    for i, (content, score) in enumerate(results, 1):
                        with st.expander(f"Result {i} (Similarity: {1-score:.2%})"):
                            st.write(content[:500] + "..." if len(content) > 500 else content)
                    
            except Exception as e:
                st.error(f"Error processing query: {e}")

with col2:
    st.subheader("📊 Quick Info")
    
    # Vector store info
    if st.session_state.rag_pipeline:
        is_init = st.session_state.rag_pipeline.is_initialized()
        if is_init:
            st.success("Vector store ready")
        else:
            st.warning("No vectors indexed")
    
    # Help section
    st.markdown("""
    ### 🆘 Tips:
    - Be specific in your questions
    - Use keywords from your docs
    - Try rephrase if no results
    - Max 3 results shown
    """)

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>Custom RAG Application | Powered by Streamlit & Ollama</p>",
    unsafe_allow_html=True
)
