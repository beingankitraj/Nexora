import streamlit as st
from utils.chat_history import init_chat_history, display_chat_history
from utils.llm_handler import get_llm_response
from utils.tools import execute_tool
import re

def main():
    st.set_page_config(page_title="AI Virtual Assistant", page_icon="🤖", layout="wide")
    
    st.title("🤖 AI Virtual Assistant")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("Configuration")
        provider = st.selectbox("Select LLM Provider", ["Google Gemini", "OpenAI", "Anthropic"])
        api_key = st.text_input(f"{provider} API Key", type="password")
        
        st.divider()
        st.markdown("### About")
        st.markdown("A powerful AI assistant built with Python and Streamlit.")

    # Initialize chat history
    init_chat_history()
    
    # Display chat messages
    display_chat_history()

    # Chat input
    if prompt := st.chat_input("What is up?"):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate response
        if not api_key:
            st.error("Please enter an API Key in the sidebar to continue.")
        else:
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                full_response = ""
                try:
                    # Check for simple commands (Rule-based for now, can be LLM-driven later)
                    if "time" in prompt.lower() and "what" in prompt.lower():
                        tool_response = execute_tool("get_time")
                        full_response = f"The current time is: {tool_response}"
                        message_placeholder.markdown(full_response)
                        st.session_state.messages.append({"role": "assistant", "content": full_response})
                    elif "open" in prompt.lower() and ("website" in prompt.lower() or "url" in prompt.lower() or "google" in prompt.lower()):
                        # Simple extraction
                        url = "google.com" # Default
                        words = prompt.split()
                        for word in words:
                            if "." in word:
                                url = word
                                break
                        tool_response = execute_tool("open_website", url=url)
                        full_response = f"{tool_response}"
                        message_placeholder.markdown(full_response)
                        st.session_state.messages.append({"role": "assistant", "content": full_response})
                    else:
                        # Call LLM handler
                        response_generator = get_llm_response(
                            provider=provider,
                            api_key=api_key,
                            messages=st.session_state.messages
                        )
                        
                        # Stream response if generator, else just display
                        if hasattr(response_generator, '__iter__') and not isinstance(response_generator, str):
                            for chunk in response_generator:
                                full_response += chunk
                                message_placeholder.markdown(full_response + "▌")
                            message_placeholder.markdown(full_response)
                        else:
                            full_response = response_generator
                            message_placeholder.markdown(full_response)
                            
                        st.session_state.messages.append({"role": "assistant", "content": full_response})
                    
                except Exception as e:
                    st.error(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
