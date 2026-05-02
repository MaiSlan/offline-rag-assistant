import streamlit as st
import os
from rag_engine import ask_assistant
from ingest import main as process_documents

st.set_page_config(page_title="Local AI Assistant", page_icon="🦙", layout="centered")

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to:", ["💬 Chat", "⚙️ Admin / Upload"])

# Ensure the data directory exists
if not os.path.exists("data"):
    os.makedirs("data")

# ==========================================
# PAGE 1: THE CHAT INTERFACE
# ==========================================
if page == "💬 Chat":
    st.title("🦙 Local Document Assistant")
    st.markdown("Ask questions about your local documents. Fully offline, private, and secure.")
    st.divider()

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat messages from history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("Ask a question about your documents..."):
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("assistant"):
            with st.spinner("Searching documents and thinking..."):
                answer, sources = ask_assistant(prompt)
                
                source_text = f"\n\n---\n*Sources: {', '.join(sources)}*" if sources else ""
                full_response = answer + source_text
                
                st.markdown(full_response)
        
        st.session_state.messages.append({"role": "assistant", "content": full_response})

# ==========================================
# PAGE 2: ADMIN & UPLOAD
# ==========================================
elif page == "⚙️ Admin / Upload":
    st.title("⚙️ Document Management")
    st.markdown("Upload new PDFs and update the AI's database.")
    
    # File uploader widget
    uploaded_files = st.file_uploader("Upload PDF Documents", type="pdf", accept_multiple_files=True)
    
    if st.button("Save Files & Update Database"):
        if uploaded_files:
            # 1. Save uploaded files to the 'data' folder
            for file in uploaded_files:
                file_path = os.path.join("data", file.name)
                with open(file_path, "wb") as f:
                    f.write(file.getbuffer())
            st.success(f"Successfully saved {len(uploaded_files)} file(s) to the data folder!")
            
            # 2. Trigger the ingestion script
            with st.spinner("Processing documents and updating the vector database. This may take a moment..."):
                process_documents()
            
            st.success("Database updated successfully! You can now switch back to the Chat page.")
        else:
            st.warning("Please upload at least one PDF file before clicking the button.")