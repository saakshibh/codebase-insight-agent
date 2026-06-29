import streamlit as st
import os
from engine import get_answer
from ingest import run_ingestion

st.set_page_config(page_title="Codebase Insight", layout="wide")

st.title("🚀 Codebase Insight Agent")

# Create Tabs
tab1, tab2 = st.tabs(["💬 Chat", "📁 Manage Data"])

with tab2:
    st.header("Upload & Index")
    uploaded_file = st.file_uploader("Drag and drop your files here", accept_multiple_files=False)
    
    # Simple status metric
    files_in_data = len(os.listdir("./data"))
    st.metric("Total Documents Indexed", files_in_data)
    
    if uploaded_file is not None:
        save_path = os.path.join("./data", uploaded_file.name)
        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        with st.spinner("Processing..."):
            run_ingestion()
            st.success("File indexed successfully!")

with tab1:
    st.header("Ask Questions")
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("What would you like to know?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response = get_answer(prompt)
            st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})