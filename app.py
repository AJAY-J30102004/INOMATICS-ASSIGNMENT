import streamlit as st
from google import genai
import os

st.set_page_config(page_title="Inomatics Assignment")
st.title("Simple Gemini Chatbot")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY environment variable not found. Please set it to continue.")
    st.stop()

# --- THE FIX: Store the client in Streamlit's memory ---
if "client" not in st.session_state:
    # Initialize the client ONLY once per session
    st.session_state.client = genai.Client(api_key=api_key)

if "chat_session" not in st.session_state:
    # Create the chat session using the saved client
    st.session_state.chat_session = st.session_state.client.chats.create(model="gemini-2.5-flash")
    st.session_state.messages = [] 

# Render the chat history in the UI
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["text"])

# Handle user input
if prompt := st.chat_input("Ask me anything..."):
    
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "text": prompt})
    
    with st.chat_message("assistant"):
        try:
            # Send message using the saved session
            response = st.session_state.chat_session.send_message(prompt)
            st.markdown(response.text)
            
            st.session_state.messages.append({"role": "assistant", "text": response.text})
        except Exception as e:
            st.error(f"An error occurred: {e}")
