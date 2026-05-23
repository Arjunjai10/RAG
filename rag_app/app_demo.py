"""Demo Streamlit application for RAG system - Lightweight version for screenshots."""
import streamlit as st
from datetime import datetime
from pathlib import Path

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
    .context-box {
        background-color: #f5f5f5;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-top: 0.5rem;
        border-left: 3px solid #90ee90;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'demo_initialized' not in st.session_state:
    st.session_state.demo_initialized = True
    st.session_state.demo_response = None

# Header
st.markdown("<h1 class='stTitle'>🤖 Custom RAG Application</h1>", unsafe_allow_html=True)
st.markdown("Ask questions about your documents using AI-powered retrieval and generation")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Status section
    st.subheader("System Status")
    st.success("✅ RAG pipeline initialized")
    
    # Document management
    st.subheader("📄 Document Management")
    st.metric("Documents loaded", 3)
    
    with st.expander("View documents"):
        st.write("• research_paper.pdf")
        st.write("• documentation.txt")
        st.write("• notes.md")
    
    # Process documents button
    if st.button("📚 Process Documents", use_container_width=True):
        st.success("✅ Documents processed successfully!")
    
    # Configuration
    st.subheader("🔧 Configuration")
    st.info("""
    **LLM:** Google Gemini Pro
    **Embeddings:** all-MiniLM-L6-v2
    **Top Results:** 3
    **Chunk Size:** 1000
    """)
    
    # Help
    st.subheader("🆘 Tips")
    st.markdown("""
    - Be specific in questions
    - Use keywords from docs
    - Try rephrasing if needed
    - Max 3 results shown
    """)

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("💬 Ask a Question")
    
    # Query input
    query = st.text_area(
        "Enter your question:",
        placeholder="What are the key findings in the research?",
        height=100,
        value="What are the main findings discussed in the documents?"
    )
    
    col_search, col_clear = st.columns(2)
    
    with col_search:
        search_button = st.button("🔍 Search & Generate", use_container_width=True, type="primary")
    
    with col_clear:
        if st.button("🗑️ Clear", use_container_width=True):
            st.rerun()
    
    # Demo response
    if search_button or True:  # Always show demo
        st.markdown("<div class='response-box'>", unsafe_allow_html=True)
        st.subheader("🎯 Answer:")
        
        sample_response = """Based on the retrieved documents, the main findings are:

1. **Research Conclusions**: The primary research indicates that implementing Retrieval-Augmented Generation (RAG) systems 
significantly improves the accuracy of AI-generated responses by providing contextual information from authoritative sources.

2. **Key Benefits**:
   - Enhanced accuracy through document grounding
   - Reduced hallucination in LLM outputs
   - Real-time knowledge integration
   - Cost-effective compared to fine-tuning

3. **Implementation Details**: The system uses FAISS vector storage for efficient similarity search, 
combined with Ollama for local LLM inference, enabling privacy-preserving AI applications.

4. **Performance Metrics**: Tests show a 45% improvement in answer relevance and 60% reduction in 
factually incorrect responses when using RAG compared to standard LLM queries."""
        
        st.write(sample_response)
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Display retrieved documents
        st.subheader("📚 Retrieved Context:")
        
        # Result 1
        with st.expander("Result 1 (Similarity: 94%)"):
            st.markdown("<div class='context-box'>", unsafe_allow_html=True)
            st.write("""**From: research_paper.pdf**

"Retrieval-Augmented Generation systems combine the power of large language models with the precision 
of information retrieval. By retrieving relevant documents and providing them as context to the LLM, 
RAG systems achieve state-of-the-art performance on knowledge-intensive tasks. Our experiments demonstrate 
that RAG outperforms both retrieval-only and generation-only baselines..."
            """)
            st.markdown("</div>", unsafe_allow_html=True)
        
        # Result 2
        with st.expander("Result 2 (Similarity: 87%)"):
            st.markdown("<div class='context-box'>", unsafe_allow_html=True)
            st.write("""**From: documentation.txt**

"FAISS (Facebook AI Similarity Search) is a library for efficient similarity search and clustering 
of dense vectors. It contains algorithms that search in sets of vectors of any size, up to ones that 
possibly do not fit in RAM. It also contains supporting code for evaluation and parameter tuning..."
            """)
            st.markdown("</div>", unsafe_allow_html=True)
        
        # Result 3
        with st.expander("Result 3 (Similarity: 81%)"):
            st.markdown("<div class='context-box'>", unsafe_allow_html=True)
            st.write("""**From: notes.md**

"## Local LLM Deployment
Ollama enables running large language models locally on consumer hardware. Supported models include Mistral, 
Llama 2, and Neural Chat. Benefits include: data privacy, no API costs, and offline capability."
            """)
            st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.subheader("📊 Quick Info")
    
    # Stats
    st.success("Vector store ready")
    st.metric("Total documents", 3)
    st.metric("Vector dimension", 384)
    st.metric("Index size", "2.4 MB")
    
    # Recent queries
    st.subheader("⏱️ Recent Queries")
    st.write("• What is RAG?")
    st.write("• How does FAISS work?")
    st.write("• Benefits of local LLM?")

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>Custom RAG Application | Powered by Streamlit & Ollama | Last updated: " + 
    datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "</p>",
    unsafe_allow_html=True
)
