import streamlit as st
from retriever import HandbookRetriever

st.set_page_config(
    page_title="MTBC Employee Handbook Chatbot",
    page_icon="📚",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        padding: 2rem;
    }
    .stTextInput {
        border-radius: 10px;
    }
    .answer-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
    }
    .question-box {
        background-color: #e3f2fd;
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.title("📚 MTBC Employee Handbook Chatbot")
st.markdown("Ask questions about MTBC BAGH Private Limited employee policies and benefits")

# Initialize session state
if 'retriever' not in st.session_state:
    with st.spinner("Loading handbook data..."):
        st.session_state.retriever = HandbookRetriever()
    st.success("✓ Handbook loaded successfully!")

if 'messages' not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("About")
    st.info("""
    This chatbot can answer questions about:
    - Employment policies
    - Leave and benefits
    - Salary and bonuses
    - Conduct and discipline
    - Work schedules
    - Security policies
    - And more!
    """)
    
    st.header("Tips")
    st.markdown("""
    - Ask specific questions for better results
    - You can ask about policies, benefits, leave, salary, conduct, etc.
    - Use clear language
    """)
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Question input
col1, col2 = st.columns([0.85, 0.15])
with col1:
    question = st.text_input(
        "Ask a question about the handbook:",
        placeholder="e.g., What is the maternity leave policy?",
        label_visibility="collapsed"
    )

with col2:
    submit_button = st.button("Ask", use_container_width=True)

# Process question
if submit_button and question:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": question})
    
    with st.chat_message("user"):
        st.markdown(question)
    
    # Generate answer
    with st.chat_message("assistant"):
        with st.spinner("Searching handbook..."):
            results = st.session_state.retriever.retrieve(question, top_k=3)
            
            if not results or all(r['score'] < 0.3 for r in results):
                answer = "I couldn't find relevant information about that topic. Please try asking about:\n- Leave policies\n- Benefits and services\n- Work schedules\n- Conduct rules\n- Salary and bonuses\n- Employment terms"
            else:
                answer = "**Based on the MTBC Employee Handbook:**\n\n"
                for i, result in enumerate(results, 1):
                    if result['score'] > 0.3:
                        answer += f"**Section {i}:**\n"
                        text = result['text']
                        if len(text) > 600:
                            answer += text[:600] + "...\n\n"
                        else:
                            answer += text + "\n\n"
        
        st.markdown(answer)
    
    # Add assistant message to history
    st.session_state.messages.append({"role": "assistant", "content": answer})

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "MTBC Employee Handbook Chatbot | Powered by RAG Technology"
    "</div>",
    unsafe_allow_html=True
)
