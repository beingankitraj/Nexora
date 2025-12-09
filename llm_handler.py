import google.generativeai as genai
# import openai
# import anthropic

def get_llm_response(provider, api_key, messages):
    """
    Get response from the selected LLM provider.
    """
    if provider == "Google Gemini":
        return get_gemini_response(api_key, messages)
    elif provider == "OpenAI":
        return "OpenAI integration coming soon..." # Placeholder
    elif provider == "Anthropic":
        return "Anthropic integration coming soon..." # Placeholder
    else:
        return "Invalid provider selected."

def get_gemini_response(api_key, messages):
    """
    Handles interaction with Google Gemini API.
    """
    genai.configure(api_key=api_key)
    
    # Convert messages to Gemini format
    # Streamlit uses {"role": "user"/"assistant", "content": "..."}
    # Gemini uses history list of contents
    
    model = genai.GenerativeModel('gemini-pro')
    
    # Construct history for context (simplified for now)
    # In a real app, we might want to map roles more carefully or use ChatSession
    
    last_message = messages[-1]['content']
    
    # Simple generation for now without full history context in this specific call 
    # (Gemini ChatSession is better for history, but for simple request/response:)
    
    # To support history properly with Gemini:
    gemini_history = []
    for msg in messages[:-1]:
        role = "user" if msg["role"] == "user" else "model"
        gemini_history.append({"role": role, "parts": [msg["content"]]})
        
    chat = model.start_chat(history=gemini_history)
    response = chat.send_message(last_message, stream=True)
    
    for chunk in response:
        if chunk.text:
            yield chunk.text
