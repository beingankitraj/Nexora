import streamlit as st

def init_chat_history():
    """
    Initialize chat history in session state if it doesn't exist.
    """
    if "messages" not in st.session_state:
        st.session_state.messages = []

def display_chat_history():
    """
    Display chat messages from history on app rerun.
    """
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
